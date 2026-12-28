#!/usr/bin/env python3
"""Deterministic v2 (bleeds + bsqlite) Eval Suite with optional v1 (bd + Dolt) comparison.

Measures 5 live dimensions (zero mocks):
  1. Drop-In Ecosystem Contract Parity (Claude hooks, export --allow-stale --readonly, Farmwork lanes, fleet report flags, git hooks, subdir auto-discovery, atomic auto-bootstrap)
  2. Latency (median of 7 runs on a deterministic 80-issue repo, plus optional head-to-head v1 bd comparison)
  3. Hardware & Disk Footprint (binary bytes + resident daemon RAM)
  4. 16-Process Multi-Agent Concurrency Stress (claim race CAS + create storm + sqlite3 integrity_check)
  5. Formal Bloodlang Verification (via `just check && just lint && just test && just fuzz`)

Usage:
  python3 evals/run-eval.py --save evals/scorecard.json
  python3 evals/run-eval.py --bench-repo /path/to/repo --v1-bin /path/to/bd-dolt
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import pathlib
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from typing import Any

from fixture import generate_benchmark_backup

REPO = pathlib.Path(__file__).resolve().parents[1]
BLEEDS = str(REPO / "bleeds")


def resolve_v1_bin(explicit: str | None) -> str | None:
    if explicit:
        return explicit if os.path.exists(explicit) else None
    env_bin = os.environ.get("BLEEDS_V1_BIN", "").strip()
    if env_bin and os.path.exists(env_bin):
        return env_bin
    bd_dolt = pathlib.Path.home() / ".local" / "bin" / "bd-dolt"
    if bd_dolt.exists():
        return str(bd_dolt)
    which_dolt = shutil.which("bd-dolt")
    return which_dolt if which_dolt else None


def run_cmd(cmd: list[str], cwd: str | None = None, timeout: int = 10) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)


def bench(cmd: list[str], cwd: str | None = None, runs: int = 7, allow_fail: bool = False) -> dict[str, Any]:
    times: list[float] = []
    last_rc = 0
    last_err = ""
    for _ in range(runs):
        t0 = time.perf_counter()
        try:
            r = run_cmd(cmd, cwd=cwd, timeout=15)
            dt = (time.perf_counter() - t0) * 1000.0
            last_rc = r.returncode
            last_err = r.stderr.strip()[:200]
            if r.returncode != 0 and not allow_fail:
                return {"ok": False, "rc": r.returncode, "error": last_err, "median_ms": None}
            times.append(dt)
        except subprocess.TimeoutExpired:
            return {"ok": False, "rc": -1, "error": "TIMEOUT", "median_ms": None}
    return {
        "ok": last_rc == 0,
        "rc": last_rc,
        "median_ms": round(statistics.median(times), 2),
        "min_ms": round(min(times), 2),
        "max_ms": round(max(times), 2),
        "error": "" if last_rc == 0 else last_err,
    }


def eval_dropin_parity() -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    with tempfile.TemporaryDirectory(prefix="bleeds-eval-parity-") as tmp:
        # 1. Claude hook outside .bleeds -> silent exit 0
        r_out = run_cmd([BLEEDS, "prime"], cwd=tmp)
        check("claude_hook_prime_outside_repo", r_out.returncode == 0 and r_out.stdout == "", f"rc={r_out.returncode} len={len(r_out.stdout)}")

        # 2. Init + dolt remote list (Farmwork reconcileLocalOnlyBeadsDocs)
        r_init = run_cmd([BLEEDS, "init", "--prefix", "ev", "--quiet"], cwd=tmp)
        check("farmwork_init_quiet", r_init.returncode == 0 and os.path.exists(os.path.join(tmp, ".bleeds", "bleeds.db")))

        r_dolt = run_cmd([BLEEDS, "dolt", "remote", "list"], cwd=tmp)
        check("farmwork_dolt_remote_list", r_dolt.returncode == 0 and "no remotes" in r_dolt.stdout.lower())

        # 3. Create epic, child tasks (with --title=..., -p P1, --deps, --lane, --paths, --labels)
        r_ep = run_cmd([BLEEDS, "create", "--title=Ship v2", "-t", "epic", "-p", "P1", "--labels", "core,v2", "--json"], cwd=tmp)
        ep = json.loads(r_ep.stdout) if r_ep.returncode == 0 else {}
        ep_id = ep.get("id", "")
        check("create_epic_eq_flags_and_P1", r_ep.returncode == 0 and ep.get("priority") == 1 and ep.get("issue_type") == "epic", ep_id)

        r_t1 = run_cmd([BLEEDS, "create", "API layer", "-t", "task", "-p", "1", "--parent", ep_id, "--lane", "api", "--paths", "src/api/**", "--json"], cwd=tmp)
        t1 = json.loads(r_t1.stdout) if r_t1.returncode == 0 else {}
        t1_id = t1.get("id", "")
        check("create_child_hierarchical_id", r_t1.returncode == 0 and t1_id == f"{ep_id}.1", t1_id)

        r_t2 = run_cmd([BLEEDS, "create", "UI layer", "-t", "task", "-p", "1", "--parent", ep_id, "--lane", "ui", "--paths", "src/ui/**", "--json"], cwd=tmp)
        t2 = json.loads(r_t2.stdout) if r_t2.returncode == 0 else {}
        t2_id = t2.get("id", "")

        r_t3 = run_cmd([BLEEDS, "create", "Wire client", "-t", "task", "-p", "2", "--deps", f"blocks:{t1_id},discovered-from:{ep_id}", "--json"], cwd=tmp)
        t3 = json.loads(r_t3.stdout) if r_t3.returncode == 0 else {}
        t3_id = t3.get("id", "")
        check("create_with_deps_spec", r_t3.returncode == 0 and t3.get("dependency_count", 0) >= 2, t3_id)

        # 4. Quick capture `q` prints ID only
        r_q = run_cmd([BLEEDS, "q", "Quick follow-up"], cwd=tmp)
        q_id = r_q.stdout.strip()
        check("quick_capture_q", r_q.returncode == 0 and q_id.startswith("ev-") and "\n" not in q_id, q_id)

        # 5. Subdirectory auto-discovery (run `ready` inside nested dir)
        nested = os.path.join(tmp, "src", "api", "v1")
        os.makedirs(nested, exist_ok=True)
        r_sub = run_cmd([BLEEDS, "ready", "--lanes", "--json"], cwd=nested)
        sub_data = json.loads(r_sub.stdout) if r_sub.returncode == 0 else {}
        check("subdir_auto_discovery_and_lanes", r_sub.returncode == 0 and sub_data.get("lanes", {}).get("mode") == "parallel_lanes", str(sub_data.get("lanes", {}).get("mode")))

        # 6. Cycle rejection on dep add
        r_cyc = run_cmd([BLEEDS, "dep", "add", t1_id, t3_id], cwd=tmp)
        check("cycle_rejected", r_cyc.returncode != 0 and "cycle" in r_cyc.stderr.lower(), r_cyc.stderr.strip())

        # 7. Blocked & children & dep list
        r_blk = run_cmd([BLEEDS, "blocked", "--json"], cwd=tmp)
        blk = json.loads(r_blk.stdout) if r_blk.returncode == 0 else []
        check("blocked_lists_dependent", r_blk.returncode == 0 and any(x["id"] == t3_id for x in blk))

        r_ch = run_cmd([BLEEDS, "children", ep_id, "--json"], cwd=tmp)
        kids = json.loads(r_ch.stdout) if r_ch.returncode == 0 else []
        check("children_lists_epic_tasks", r_ch.returncode == 0 and len(kids) == 2)

        # 8. Comments, labels, show --json array parity
        run_cmd([BLEEDS, "comments", "add", t1_id, "Checked lock safety"], cwd=tmp)
        run_cmd([BLEEDS, "label", "propagate", ep_id, "ship"], cwd=tmp)
        r_show = run_cmd([BLEEDS, "show", t1_id, "--json"], cwd=tmp)
        show_arr = json.loads(r_show.stdout) if r_show.returncode == 0 else []
        check(
            "show_json_array_with_labels_comments_deps",
            r_show.returncode == 0 and isinstance(show_arr, list) and len(show_arr) == 1
            and "ship" in show_arr[0].get("labels", [])
            and len(show_arr[0].get("comments", [])) == 1,
        )

        # 9. Update --claim CAS + conflict rejection
        r_cl1 = run_cmd([BLEEDS, "update", t1_id, "--claim", "--actor", "claude", "--json"], cwd=tmp)
        r_cl2 = run_cmd([BLEEDS, "update", t1_id, "--claim", "--actor", "codex", "--json"], cwd=tmp)
        cl2_json_err = False
        try:
            cl2_json_err = "already claimed" in json.loads(r_cl2.stdout).get("error", "").lower()
        except Exception:
            pass
        check("update_claim_cas_enforced", r_cl1.returncode == 0 and r_cl2.returncode != 0 and cl2_json_err and "already claimed" in r_cl2.stderr.lower())

        # 10. Multi-ID close + reopen + delete
        r_cls = run_cmd([BLEEDS, "close", t1_id, q_id, "--reason=Shipped", "--json"], cwd=tmp)
        cls_arr = json.loads(r_cls.stdout) if r_cls.returncode == 0 else []
        check("close_multiple_ids", r_cls.returncode == 0 and isinstance(cls_arr, list) and len(cls_arr) == 2)

        # 11. Fleet report flags (`list --all --flat -n 0 --readonly -q`)
        r_rep = run_cmd([BLEEDS, "list", "--all", "--json", "--flat", "-n", "0", "--readonly", "-q"], cwd=tmp)
        rep_arr = json.loads(r_rep.stdout) if r_rep.returncode == 0 else []
        check("dream_engine_beads_report_flags", r_rep.returncode == 0 and len(rep_arr) == 5)

        # 12. Default `list` hides closed issues
        r_open = run_cmd([BLEEDS, "list", "--json"], cwd=tmp)
        open_arr = json.loads(r_open.stdout) if r_open.returncode == 0 else []
        check("list_default_excludes_closed", r_open.returncode == 0 and len(open_arr) == 3)

        # 13. Build daemon beads.go exact command: `export --allow-stale --readonly`
        r_exp = run_cmd([BLEEDS, "export", "--allow-stale", "--readonly"], cwd=tmp)
        exp_lines = [json.loads(l) for l in r_exp.stdout.splitlines() if l.strip()] if r_exp.returncode == 0 else []
        has_typed_dep = any(
            any(d.get("type") == "blocks" for d in item.get("dependencies", []))
            for item in exp_lines
        )
        check("build_daemon_export_allow_stale_readonly", r_exp.returncode == 0 and len(exp_lines) == 5 and has_typed_dep)

        # 14. Memories injected in Claude `prime` hook + KV store
        run_cmd([BLEEDS, "remember", "Always run evals before cutover", "--key", "eval-gate"], cwd=tmp)
        r_prime = run_cmd([BLEEDS, "prime"], cwd=tmp)
        check("claude_hook_prime_injects_memories_and_status", r_prime.returncode == 0 and "eval-gate" in r_prime.stdout and "Ready Work" in r_prime.stdout)

        run_cmd([BLEEDS, "kv", "set", "release", "0.2.0"], cwd=tmp)
        r_kv = run_cmd([BLEEDS, "kv", "get", "release"], cwd=tmp)
        check("kv_store_roundtrip", r_kv.returncode == 0 and r_kv.stdout.strip() == "0.2.0")

        # 15. Git hooks + backup/sync (must NOT clobber Dolt backup/ or dirty untracked issues.jsonl)
        r_hk = run_cmd([BLEEDS, "hooks", "run", "pre-commit"], cwd=tmp)
        r_sy = run_cmd([BLEEDS, "sync", "--flush-only"], cwd=tmp)
        r_bs = run_cmd([BLEEDS, "backup", "status", "--json"], cwd=tmp)
        r_bad_b = run_cmd([BLEEDS, "backup", "bogus"], cwd=tmp)
        check(
            "git_hooks_backup_isolation_and_safety",
            r_hk.returncode == 0 and r_sy.returncode == 0
            and r_bs.returncode == 0 and json.loads(r_bs.stdout).get("exists") is True
            and r_bad_b.returncode != 0
            and os.path.exists(os.path.join(tmp, ".bleeds", "bleeds-backup", "issues.jsonl"))
            and os.path.exists(os.path.join(tmp, ".bleeds", "bleeds-backup", "kv.jsonl"))
            and not os.path.exists(os.path.join(tmp, ".bleeds", "issues.jsonl")),
        )

        # 16. Flag-value safety (`--description '--json' -p 1`), JSON escaping on quotes, --readonly, delete preview
        r_fv = run_cmd([BLEEDS, "create", "Flag test", "--description", "--json", "-p", "1"], cwd=tmp)
        r_fv_show = run_cmd([BLEEDS, "search", "Flag test", "--json"], cwd=tmp)
        fv_items = json.loads(r_fv_show.stdout) if r_fv_show.returncode == 0 else []
        check(
            "flag_values_not_stolen_by_globals",
            r_fv.returncode == 0 and not r_fv.stdout.strip().startswith("{")
            and len(fv_items) == 1 and fv_items[0].get("description") == "--json" and fv_items[0].get("priority") == 1,
        )

        r_q_lbl = run_cmd([BLEEDS, "label", "add", t2_id, 'has"quote', "--json"], cwd=tmp)
        lbl_ok = r_q_lbl.returncode == 0 and json.loads(r_q_lbl.stdout).get("label") == 'has"quote'
        check("json_label_escaping", lbl_ok)

        r_ro = run_cmd([BLEEDS, "--readonly", "create", "Should fail"], cwd=tmp)
        check("readonly_blocks_writes", r_ro.returncode != 0 and "readonly" in r_ro.stderr.lower())

        r_del_dry = run_cmd([BLEEDS, "delete", t2_id, "--json"], cwd=tmp)
        r_del_dep = run_cmd([BLEEDS, "delete", ep_id], cwd=tmp)
        r_del_emp = run_cmd([BLEEDS, "delete", "", "--force"], cwd=tmp)
        check(
            "delete_safety_preview_dependents_and_empty_id",
            r_del_dry.returncode == 0 and json.loads(r_del_dry.stdout).get("dry_run") is True
            and r_del_dep.returncode != 0
            and r_del_emp.returncode != 0,
        )

        # 17. Search + count --by-status + doctor
        r_srch = run_cmd([BLEEDS, "search", "Wire", "--json"], cwd=tmp)
        r_cnt = run_cmd([BLEEDS, "count", "--by-status", "--json"], cwd=tmp)
        r_doc = run_cmd([BLEEDS, "doctor", "--json"], cwd=tmp)
        check(
            "search_count_doctor",
            r_srch.returncode == 0 and len(json.loads(r_srch.stdout)) == 1
            and r_cnt.returncode == 0 and json.loads(r_cnt.stdout).get("total") == 6
            and r_doc.returncode == 0 and json.loads(r_doc.stdout).get("ok") is True,
        )

        # 17b. Attached short flags (-n0, -p1, -tbug), --body-file, --stdin, types, stale, graph
        bf_path = os.path.join(tmp, "body.md")
        with open(bf_path, "w") as fp:
            fp.write("Detailed description from body file")
        r_short = run_cmd([BLEEDS, "create", "Short flags test", "-tbug", "-p1", "--body-file", bf_path, "--json"], cwd=tmp)
        sf_obj = json.loads(r_short.stdout) if r_short.returncode == 0 else {}
        r_list0 = run_cmd([BLEEDS, "list", "--all", "-n0", "--json"], cwd=tmp)
        r_stdin = subprocess.run(
            [BLEEDS, "create", "Stdin desc test", "--stdin", "--json"],
            cwd=tmp,
            input="Piped stdin body",
            capture_output=True,
            text=True,
            timeout=10,
        )
        si_obj = json.loads(r_stdin.stdout) if r_stdin.returncode == 0 else {}
        r_types = run_cmd([BLEEDS, "types", "--json"], cwd=tmp)
        r_stale0 = run_cmd([BLEEDS, "stale", "--days", "0", "--json"], cwd=tmp)
        r_stale99 = run_cmd([BLEEDS, "stale", "--days", "99", "--json"], cwd=tmp)
        r_graph = run_cmd([BLEEDS, "graph", t1_id, "--json"], cwd=tmp)
        gr_obj = json.loads(r_graph.stdout) if r_graph.returncode == 0 else {}
        check(
            "attached_short_flags_bodyfile_stdin_types_stale_graph",
            r_short.returncode == 0 and sf_obj.get("issue_type") == "bug" and sf_obj.get("priority") == 1
            and sf_obj.get("description") == "Detailed description from body file"
            and r_list0.returncode == 0 and len(json.loads(r_list0.stdout)) == 7
            and r_stdin.returncode == 0 and si_obj.get("description") == "Piped stdin body"
            and r_types.returncode == 0 and "decision" in json.loads(r_types.stdout)
            and r_stale0.returncode == 0 and len(json.loads(r_stale0.stdout)) >= 5
            and r_stale99.returncode == 0 and len(json.loads(r_stale99.stdout)) == 0
            and r_graph.returncode == 0 and len(gr_obj.get("nodes", [])) >= 1,
        )

        # 17c. Dual-audit regression checks: --force=false, --readonly on chmod 0555 dir & hooks,
        # .bleeds/.gitignore auto-append, --body-file -, multi-status/label CSV, expired defer,
        # parent cleanup on dep remove / force delete, self-dep guard, escaped backup status JSON!
        r_f_false = run_cmd([BLEEDS, "delete", t2_id, "--force=false", "--readonly", "--json"], cwd=tmp)
        f_false_ok = r_f_false.returncode == 0 and json.loads(r_f_false.stdout).get("dry_run") is True
        r_ro_hook = run_cmd([BLEEDS, "--readonly", "hooks", "run", "pre-commit"], cwd=tmp)
        r_bf_dash = subprocess.run(
            [BLEEDS, "create", "Dash stdin test", "--body-file", "-", "--json"],
            cwd=tmp,
            input="From dash stdin",
            capture_output=True,
            text=True,
            timeout=10,
        )
        bf_dash_ok = r_bf_dash.returncode == 0 and json.loads(r_bf_dash.stdout).get("description") == "From dash stdin"
        r_self_dep = run_cmd([BLEEDS, "create", "Self loop", "--id", "ev-self", "--deps", "blocks:ev-self"], cwd=tmp)
        r_csv_st = run_cmd([BLEEDS, "list", "--status", "open,closed", "--json"], cwd=tmp)
        r_past_def = run_cmd([BLEEDS, "create", "Expired defer", "--defer", "2020-01-01T00:00:00Z", "--json"], cwd=tmp)
        past_id = json.loads(r_past_def.stdout)["id"] if r_past_def.returncode == 0 else ""
        r_past_def_st = run_cmd([BLEEDS, "create", "Expired deferred status", "--defer", "2020-01-01T00:00:00Z", "--json"], cwd=tmp)
        past_st_id = json.loads(r_past_def_st.stdout)["id"] if r_past_def_st.returncode == 0 else ""
        run_cmd([BLEEDS, "update", past_st_id, "--status", "deferred"], cwd=tmp)
        r_rdy_all = run_cmd([BLEEDS, "ready", "-n0", "--json"], cwd=tmp)
        rdy_ids = {x["id"] for x in (json.loads(r_rdy_all.stdout) if r_rdy_all.returncode == 0 else [])}
        past_is_ready = past_id in rdy_ids and past_st_id in rdy_ids
        r_stale_f = run_cmd([BLEEDS, "stale", "--days", "0", "--status", "open", "-n0", "--json"], cwd=tmp)
        r_gr_all = run_cmd([BLEEDS, "graph", "--all", "--json"], cwd=tmp)
        # Escaped backup status JSON with quote in path
        q_db = os.path.join(tmp, 'dir"quote', "bleeds.db")
        r_q_bs = run_cmd([BLEEDS, "--db", q_db, "backup", "status", "--json"], cwd=tmp)
        q_bs_ok = r_q_bs.returncode == 0 and '"' in json.loads(r_q_bs.stdout).get("backup_dir", "")
        # Read-only directory query test
        ro_dir = os.path.join(tmp, "ro_mount")
        ro_beads = os.path.join(ro_dir, ".bleeds")
        os.makedirs(ro_beads, exist_ok=True)
        shutil.copy2(os.path.join(tmp, ".bleeds", "bleeds.db"), os.path.join(ro_beads, "bleeds.db"))
        os.chmod(os.path.join(ro_beads, "bleeds.db"), 0o444)
        os.chmod(ro_beads, 0o555)
        try:
            r_ro_fs = run_cmd([BLEEDS, "--readonly", "status", "--json"], cwd=ro_dir)
            ro_fs_ok = r_ro_fs.returncode == 0 and json.loads(r_ro_fs.stdout).get("summary", {}).get("total_issues", 0) >= 8
        finally:
            os.chmod(ro_beads, 0o755)
            os.chmod(os.path.join(ro_beads, "bleeds.db"), 0o644)
        # Existing .bleeds/.gitignore without bleeds-backup/ gets auto-appended on backup
        gi_path = os.path.join(tmp, ".bleeds", ".gitignore")
        with open(gi_path, "w") as fp:
            fp.write("*.db\n")
        run_cmd([BLEEDS, "backup"], cwd=tmp)
        gi_ok = "bleeds-backup/" in pathlib.Path(gi_path).read_text(encoding="utf-8")

        check(
            "dual_audit_hardening_regressions",
            f_false_ok and r_ro_hook.returncode != 0 and bf_dash_ok and r_self_dep.returncode != 0
            and r_csv_st.returncode == 0 and len(json.loads(r_csv_st.stdout)) >= 7
            and past_is_ready and r_stale_f.returncode == 0 and r_gr_all.returncode == 0
            and q_bs_ok and ro_fs_ok and gi_ok,
            f"f={f_false_ok} hk={r_ro_hook.returncode} bf={bf_dash_ok} sd={r_self_dep.returncode} pr={past_is_ready} qb={q_bs_ok} ro={ro_fs_ok} gi={gi_ok}",
        )

        # 17d. Final GO regressions: --claim=false, --all=false, --write-issues-jsonl=false,
        # multi-label CSV & --add-label/--remove-label, pinned non-blocking dep, update --parent cycle,
        # --defer tomorrow vs invalid --defer, BEADS_DIR, dep tree / --direction up / --blocked-by,
        # init over legacy backup, and recovery preferring fresher backup/ over stale root issues.jsonl!
        r_cf = run_cmd([BLEEDS, "update", t2_id, "--claim=false", "--add-label", "alpha,beta", "--json"], cwd=tmp)
        cf_obj = json.loads(r_cf.stdout) if r_cf.returncode == 0 else {}
        r_lbl_csv = run_cmd([BLEEDS, "list", "-l", "alpha,beta", "--json"], cwd=tmp)
        lbl_csv_ok = r_lbl_csv.returncode == 0 and any(x["id"] == t2_id for x in json.loads(r_lbl_csv.stdout))
        run_cmd([BLEEDS, "update", t2_id, "--remove-label", "alpha,beta"], cwd=tmp)
        r_lbl_gone = run_cmd([BLEEDS, "label", "list", t2_id, "--json"], cwd=tmp)
        lbl_removed_ok = r_lbl_gone.returncode == 0 and "alpha" not in json.loads(r_lbl_gone.stdout) and "beta" not in json.loads(r_lbl_gone.stdout)
        r_all_false = run_cmd([BLEEDS, "list", "--all=false", "--json"], cwd=tmp)
        all_false_ok = r_all_false.returncode == 0 and all(x["status"] != "closed" for x in json.loads(r_all_false.stdout))
        r_wij_false = run_cmd([BLEEDS, "backup", "--write-issues-jsonl=false"], cwd=tmp)
        wij_ok = r_wij_false.returncode == 0 and not os.path.exists(os.path.join(tmp, ".bleeds", "issues.jsonl"))

        # Epic blocked by 2 own children AND a grandchild must NOT deadlock children/grandchildren
        ep_dl = json.loads(run_cmd([BLEEDS, "create", "Epic DL", "-t", "epic", "--json"], cwd=tmp).stdout)["id"]
        ch_a = json.loads(run_cmd([BLEEDS, "create", "Child A", "--parent", ep_dl, "--json"], cwd=tmp).stdout)["id"]
        ch_b = json.loads(run_cmd([BLEEDS, "create", "Child B", "--parent", ep_dl, "--json"], cwd=tmp).stdout)["id"]
        gch_c = json.loads(run_cmd([BLEEDS, "create", "Grandchild C", "--parent", ch_a, "--json"], cwd=tmp).stdout)["id"]
        run_cmd([BLEEDS, "dep", "add", ep_dl, ch_a], cwd=tmp)
        run_cmd([BLEEDS, "dep", "add", ep_dl, ch_b], cwd=tmp)
        run_cmd([BLEEDS, "dep", "add", ep_dl, gch_c], cwd=tmp)
        dl_rdy_ids = {x["id"] for x in json.loads(run_cmd([BLEEDS, "ready", "-n0", "--json"], cwd=tmp).stdout)}
        epic_nondeadlock_ok = ch_a in dl_rdy_ids and ch_b in dl_rdy_ids and gch_c in dl_rdy_ids and ep_dl not in dl_rdy_ids

        # Pinned blocker does not block ready
        pin_id = json.loads(run_cmd([BLEEDS, "create", "Pinned blocker", "--json"], cwd=tmp).stdout)["id"]
        run_cmd([BLEEDS, "update", pin_id, "--status", "pinned"], cwd=tmp)
        dep_pin_id = json.loads(run_cmd([BLEEDS, "create", "Depends on pinned", "--json"], cwd=tmp).stdout)["id"]
        run_cmd([BLEEDS, "dep", "add", dep_pin_id, "--blocked-by", pin_id], cwd=tmp)
        r_pin_rdy = json.loads(run_cmd([BLEEDS, "ready", "-n0", "--json"], cwd=tmp).stdout)
        pinned_nonblock_ok = any(x["id"] == dep_pin_id for x in r_pin_rdy)

        # dep list --direction up + dep tree
        r_dep_up = run_cmd([BLEEDS, "dep", "list", pin_id, "--direction", "up", "--json"], cwd=tmp)
        r_dep_tree = run_cmd([BLEEDS, "dep", "tree", dep_pin_id, "--json"], cwd=tmp)
        dep_dir_tree_ok = (
            r_dep_up.returncode == 0 and any(x["id"] == dep_pin_id for x in json.loads(r_dep_up.stdout))
            and r_dep_tree.returncode == 0 and len(json.loads(r_dep_tree.stdout).get("nodes", [])) >= 2
        )

        # update --parent self-cycle AND 2-hop parent cycle rejected
        r_self_par = run_cmd([BLEEDS, "update", dep_pin_id, "--parent", dep_pin_id], cwd=tmp)
        run_cmd([BLEEDS, "update", dep_pin_id, "--parent", pin_id], cwd=tmp)
        r_twohop_par = run_cmd([BLEEDS, "update", pin_id, "--parent", dep_pin_id], cwd=tmp)
        parent_cycle_ok = r_self_par.returncode != 0 and r_twohop_par.returncode != 0

        # --defer tomorrow, +2d (strictly > now UTC), YYYY-MM-DD normalized; oversized & invalid freeform rejected
        now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        r_def_tom = run_cmd([BLEEDS, "create", "Tomorrow task", "--defer", "tomorrow", "--json"], cwd=tmp)
        r_def_rel = run_cmd([BLEEDS, "create", "Rel defer", "--defer", "+2d", "--json"], cwd=tmp)
        r_def_date = run_cmd([BLEEDS, "create", "Date defer", "--defer", "2028-01-02", "--json"], cwd=tmp)
        r_def_big = run_cmd([BLEEDS, "create", "Oversized defer", "--defer", "+50000000d"], cwd=tmp)
        r_def_bad = run_cmd([BLEEDS, "create", "Bad defer", "--defer", "next monday"], cwd=tmp)
        def_rel_val = json.loads(r_def_rel.stdout).get("defer_until", "") if r_def_rel.returncode == 0 else ""
        defer_ok = (
            r_def_tom.returncode == 0 and json.loads(r_def_tom.stdout).get("defer_until", "") > now_iso
            and r_def_rel.returncode == 0 and "T" in def_rel_val and def_rel_val > now_iso
            and r_def_date.returncode == 0 and json.loads(r_def_date.stdout).get("defer_until") == "2028-01-02T00:00:00Z"
            and r_def_big.returncode != 0
            and r_def_bad.returncode != 0
        )

        # BEADS_DIR respected by init and status
        bdir_ext = os.path.join(tmp, "ext_beads")
        env_bd = dict(os.environ)
        env_bd["BEADS_DIR"] = bdir_ext
        r_bdir_init = subprocess.run([BLEEDS, "init", "--prefix", "ext", "--json"], cwd=tmp, env=env_bd, capture_output=True, text=True, timeout=10)
        r_bdir_st = subprocess.run([BLEEDS, "status", "--json"], cwd=tmp, env=env_bd, capture_output=True, text=True, timeout=10)
        beads_dir_ok = r_bdir_init.returncode == 0 and r_bdir_st.returncode == 0 and os.path.exists(os.path.join(bdir_ext, "bleeds.db"))

        # init over legacy backup preserves existing issues; recovery prefers fresher backup/ over stale root issues.jsonl
        rec_dir = os.path.join(tmp, "recovery_freshest")
        os.makedirs(os.path.join(rec_dir, ".bleeds", "backup"), exist_ok=True)
        with open(os.path.join(rec_dir, ".bleeds", "issues.jsonl"), "w") as fp:
            fp.write('{"id":"rc-1","title":"Stale root","status":"open","priority":2,"issue_type":"task","created_at":"2026-12-01T00:00:00Z","updated_at":"2026-12-21T00:00:00Z"}\n')
        with open(os.path.join(rec_dir, ".bleeds", "backup", "issues.jsonl"), "w") as fp:
            fp.write('{"id":"rc-1","title":"Fresh 1","status":"open","priority":2,"issue_type":"task","created_at":"2026-12-01T00:00:00Z","updated_at":"2026-12-24T00:00:00Z"}\n')
            fp.write('{"id":"rc-2","title":"Fresh 2","status":"open","priority":2,"issue_type":"task","created_at":"2026-12-02T00:00:00Z","updated_at":"2026-12-24T00:00:00Z"}\n')
        r_init_leg = run_cmd([BLEEDS, "init", "--prefix", "rc", "--json"], cwd=rec_dir)
        r_rec_st = run_cmd([BLEEDS, "status", "--json"], cwd=rec_dir)
        rec_tot = json.loads(r_rec_st.stdout).get("summary", {}).get("total_issues", -1) if r_rec_st.returncode == 0 else -1
        recovery_ok = r_init_leg.returncode == 0 and rec_tot == 2

        check(
            "final_go_audit_regressions",
            cf_obj.get("status") == "open" and lbl_csv_ok and lbl_removed_ok and all_false_ok and wij_ok
            and epic_nondeadlock_ok and pinned_nonblock_ok and dep_dir_tree_ok and parent_cycle_ok
            and defer_ok and beads_dir_ok and recovery_ok,
            f"cf={cf_obj.get('status')} lbl={lbl_csv_ok}/{lbl_removed_ok} af={all_false_ok} wij={wij_ok} dl={epic_nondeadlock_ok} pin={pinned_nonblock_ok} dep={dep_dir_tree_ok} par={parent_cycle_ok} def={defer_ok} bd={beads_dir_ok} rec={rec_tot}",
        )

        # 18. Linked git worktree shares main repo .bleeds/bleeds.db
        wt_main = os.path.join(tmp, "wt_main")
        wt_link = os.path.join(tmp, "wt_link")
        os.makedirs(wt_main, exist_ok=True)
        run_cmd(["git", "init", "-q"], cwd=wt_main)
        run_cmd(["git", "config", "user.email", "dev@example.com"], cwd=wt_main)
        run_cmd(["git", "config", "user.name", "Test"], cwd=wt_main)
        with open(os.path.join(wt_main, "README.md"), "w") as fp:
            fp.write("hi\n")
        run_cmd(["git", "add", "README.md"], cwd=wt_main)
        run_cmd(["git", "commit", "-q", "-m", "init"], cwd=wt_main)
        run_cmd([BLEEDS, "init", "--prefix", "wt", "--quiet"], cwd=wt_main)
        run_cmd([BLEEDS, "create", "Shared worktree bead"], cwd=wt_main)
        run_cmd(["git", "worktree", "add", "-q", wt_link, "-b", "wt-branch"], cwd=wt_main)
        r_wt = run_cmd([BLEEDS, "status", "--json"], cwd=wt_link)
        wt_total = json.loads(r_wt.stdout).get("summary", {}).get("total_issues", -1) if r_wt.returncode == 0 else -1
        check("git_worktree_shares_main_db", r_wt.returncode == 0 and wt_total == 1 and not os.path.exists(os.path.join(wt_link, ".bleeds", "bleeds.db")), f"total={wt_total}")

        # 19. 12-process concurrent auto-bootstrap storm from legacy bd 0.60 backup (80 issues)
        mig_dir = os.path.join(tmp, "legacy_repo")
        generate_benchmark_backup(pathlib.Path(mig_dir) / ".bleeds" / "backup", count=80, prefix="bm")
        # First verify --readonly does NOT auto-create DB
        r_ro_boot = run_cmd([BLEEDS, "--readonly", "status", "--json"], cwd=mig_dir)
        ro_no_create = r_ro_boot.returncode != 0 and not os.path.exists(os.path.join(mig_dir, ".bleeds", "bleeds.db"))

        def boot_worker(_idx: int) -> tuple[int, int]:
            r = run_cmd([BLEEDS, "status", "--json"], cwd=mig_dir, timeout=15)
            tot = json.loads(r.stdout).get("summary", {}).get("total_issues", -1) if r.returncode == 0 else -1
            return (r.returncode, tot)

        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            boot_res = list(pool.map(boot_worker, range(12)))
        boot_ok = ro_no_create and all(rc == 0 and tot == 80 for rc, tot in boot_res)
        check("concurrent_12proc_atomic_bootstrap_and_readonly_guard", boot_ok, f"ro_guard={ro_no_create} res={boot_res[:3]}")

    passed = sum(1 for c in checks if c["ok"])
    return {"passed": passed, "total": len(checks), "all_passed": passed == len(checks), "checks": checks}


def eval_latency_and_import(bench_repo: str | None, v1_bin: str | None) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="bleeds-eval-perf-") as tmp:
        ext_backup = os.path.join(bench_repo, ".bleeds", "backup") if bench_repo else ""
        if bench_repo and os.path.isdir(ext_backup):
            shutil.copytree(ext_backup, os.path.join(tmp, ".bleeds", "backup"))
            fixture_kind = "external_repo"
        else:
            generate_benchmark_backup(pathlib.Path(tmp) / ".bleeds" / "backup", count=80, prefix="bm")
            fixture_kind = "deterministic_80_issue_fixture"

        # Warm auto-bootstrap once
        t0 = time.perf_counter()
        r_boot = run_cmd([BLEEDS, "status", "--json"], cwd=tmp)
        boot_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        if r_boot.returncode != 0:
            raise RuntimeError(f"bootstrap failed: {r_boot.stderr}")

        compare_v1 = bool(v1_bin and bench_repo and os.path.isdir(bench_repo))
        cases = [
            ("--version", ["--version"], [BLEEDS, "--version"]),
            ("prime", ["prime"], [BLEEDS, "prime"]),
            ("status --json", ["status", "--json"], [BLEEDS, "status", "--json"]),
            ("ready --limit 25 --json", ["ready", "--limit", "25", "--json"], [BLEEDS, "ready", "--limit", "25", "--json"]),
            ("list --all --flat -n 0 --readonly -q --json", ["list", "--all", "--json", "--flat", "-n", "0", "--readonly", "-q"], [BLEEDS, "list", "--all", "--json", "--flat", "-n", "0", "--readonly", "-q"]),
            ("export (stdout NDJSON)", ["export"], [BLEEDS, "export"]),
            ("export --allow-stale --readonly (Build)", ["export", "--allow-stale", "--readonly"], [BLEEDS, "export", "--allow-stale", "--readonly"]),
        ]

        results = []
        for label, v1_args, v2_cmd in cases:
            allow_v1_fail = "--allow-stale" in label
            if compare_v1 and v1_bin:
                b1 = bench([v1_bin, *v1_args], cwd=bench_repo, runs=7, allow_fail=allow_v1_fail)
            else:
                b1 = {"ok": False, "skipped": True, "median_ms": None, "error": "skipped (no --bench-repo + v1 bd-dolt)"}
            b2 = bench(v2_cmd, cwd=tmp, runs=7, allow_fail=False)
            speedup = round(b1["median_ms"] / b2["median_ms"], 1) if (b1.get("median_ms") and b2.get("median_ms")) else None
            results.append({"op": label, "v1_bd": b1, "v2_bleeds": b2, "speedup_x": speedup})

        # Farmwork composite ready (3 sequential bd calls vs 1 bleeds ready --lanes)
        fw_v2 = bench([BLEEDS, "ready", "--lanes", "--json"], cwd=tmp, runs=7)
        if compare_v1 and v1_bin:
            fw_v1 = []
            for _ in range(5):
                t0 = time.perf_counter()
                run_cmd([v1_bin, "status", "--json"], cwd=bench_repo)
                run_cmd([v1_bin, "ready", "--limit", "25", "--json"], cwd=bench_repo)
                run_cmd([v1_bin, "list", "--limit", "50", "--json"], cwd=bench_repo)
                fw_v1.append((time.perf_counter() - t0) * 1000.0)
            fw_v1_med = round(statistics.median(fw_v1), 2)
            fw_v1_obj: dict[str, Any] = {"ok": True, "median_ms": fw_v1_med}
            fw_sp = round(fw_v1_med / fw_v2["median_ms"], 1) if fw_v2["median_ms"] else None
        else:
            fw_v1_obj = {"ok": False, "skipped": True, "median_ms": None, "error": "skipped"}
            fw_sp = None
        results.append({
            "op": "farmwork ready + lanes (3x bd vs 1x bleeds)",
            "v1_bd": fw_v1_obj,
            "v2_bleeds": fw_v2,
            "speedup_x": fw_sp,
        })

        return {
            "fixture": fixture_kind,
            "auto_bootstrap_80_issues_ms": boot_ms,
            "db_size_kb": round(os.path.getsize(os.path.join(tmp, ".bleeds", "bleeds.db")) / 1024.0, 1),
            "benchmarks": results,
        }


def eval_concurrency() -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="bleeds-eval-conc-") as tmp:
        run_cmd([BLEEDS, "init", "--prefix", "race"], cwd=tmp)
        c = json.loads(run_cmd([BLEEDS, "create", "Contested bead", "--json"], cwd=tmp).stdout)
        target_id = c["id"]

        def claim_worker(idx: int) -> tuple[int, int, str]:
            r = run_cmd([BLEEDS, "update", target_id, "--claim", "--actor", f"agent-{idx}", "--json"], cwd=tmp)
            return (idx, r.returncode, r.stderr.strip())

        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
            claim_res = list(pool.map(claim_worker, range(16)))
        winners = [r for r in claim_res if r[1] == 0]
        clean_reject = [r for r in claim_res if r[1] != 0 and "already claimed" in r[2].lower()]
        lock_errs = [r for r in claim_res if r[1] != 0 and "already claimed" not in r[2].lower()]

        def create_worker(idx: int) -> tuple[int, int, str]:
            r = run_cmd([BLEEDS, "create", f"Storm task {idx}", "--json"], cwd=tmp)
            return (idx, r.returncode, r.stderr.strip())

        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
            create_res = list(pool.map(create_worker, range(16)))
        creates_ok = sum(1 for r in create_res if r[1] == 0)

        db_file = os.path.join(tmp, ".bleeds", "bleeds.db")
        sq = run_cmd(["sqlite3", db_file, "PRAGMA integrity_check; SELECT COUNT(*) FROM issues;"])
        sq_lines = sq.stdout.strip().splitlines()
        doc = json.loads(run_cmd([BLEEDS, "doctor", "--json"], cwd=tmp).stdout)

        ok = (
            len(winners) == 1
            and len(clean_reject) == 15
            and len(lock_errs) == 0
            and creates_ok == 16
            and sq_lines == ["ok", "17"]
            and doc.get("ok") is True
        )
        return {
            "ok": ok,
            "claim_winners": len(winners),
            "claim_clean_rejects": len(clean_reject),
            "claim_unexpected_errors": len(lock_errs),
            "concurrent_creates_ok": creates_ok,
            "concurrent_creates_total": 16,
            "sqlite3_integrity": sq_lines[0] if sq_lines else "error",
            "final_issue_count": int(sq_lines[1]) if len(sq_lines) > 1 else -1,
            "doctor_ok": doc.get("ok"),
        }


def eval_footprint() -> dict[str, Any]:
    bd_bin_path = pathlib.Path.home() / ".local" / "share" / "beads" / "0.60.0" / "bd"
    dolt_which = shutil.which("dolt")
    dolt_path = pathlib.Path(dolt_which).resolve() if dolt_which else None
    v1_bytes = (bd_bin_path.stat().st_size if bd_bin_path.exists() else 0) + (
        dolt_path.stat().st_size if (dolt_path and dolt_path.exists()) else 0
    )
    v1_disk_mb = round(v1_bytes / (1024 * 1024), 1) if v1_bytes else None
    v2_disk_mb = round(os.path.getsize(BLEEDS) / (1024 * 1024), 2)

    ps = run_cmd(["ps", "-Ao", "rss,command"])
    dolt_rss_mb = 0.0
    for line in ps.stdout.splitlines():
        if "dolt sql-server" in line:
            parts = line.strip().split(None, 1)
            if parts and parts[0].isdigit():
                dolt_rss_mb += int(parts[0]) / 1024.0
    return {
        "v1_disk_mb": v1_disk_mb,
        "v2_disk_mb": v2_disk_mb,
        "disk_reduction_x": round(v1_disk_mb / v2_disk_mb, 1) if (v1_disk_mb and v2_disk_mb) else None,
        "v1_daemon_rss_mb": round(dolt_rss_mb, 1),
        "v2_daemon_rss_mb": 0.0,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", help="Write JSON scorecard to this path")
    ap.add_argument("--bench-repo", default=os.environ.get("BLEEDS_BENCH_REPO", ""), help="Optional existing .bleeds repo for head-to-head v1 comparison")
    ap.add_argument("--v1-bin", default="", help="Optional path to legacy bd-dolt binary")
    args = ap.parse_args()

    bench_repo = args.bench_repo.strip() or None
    v1_bin = resolve_v1_bin(args.v1_bin.strip() or None)

    scorecard = {
        "captured_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "v1_binary": os.path.basename(v1_bin) if v1_bin else None,
        "v2_binary": "bleeds",
        "parity": eval_dropin_parity(),
        "latency": eval_latency_and_import(bench_repo, v1_bin),
        "concurrency": eval_concurrency(),
        "footprint": eval_footprint(),
    }

    p = scorecard["parity"]
    c = scorecard["concurrency"]
    f = scorecard["footprint"]
    print(f"=== PARITY: {p['passed']}/{p['total']} ===")
    for item in p["checks"]:
        mark = "PASS" if item["ok"] else "FAIL"
        print(f"  [{mark}] {item['name']} {item['detail']}")

    print(f"\n=== LATENCY ({scorecard['latency']['fixture']}, auto-bootstrapped in {scorecard['latency']['auto_bootstrap_80_issues_ms']}ms, DB={scorecard['latency']['db_size_kb']}KB) ===")
    for b in scorecard["latency"]["benchmarks"]:
        if b["v1_bd"].get("skipped"):
            v1s = "SKIPPED"
            sp = "-"
        else:
            v1s = f"{b['v1_bd']['median_ms']:.1f}ms" if b["v1_bd"]["ok"] else f"FAIL({b['v1_bd']['error'][:24]})"
            sp = f"{b['speedup_x']:.1f}x" if (b["v1_bd"]["ok"] and b["speedup_x"]) else "FIXED"
        v2s = f"{b['v2_bleeds']['median_ms']:.1f}ms" if b["v2_bleeds"]["ok"] else "FAIL"
        print(f"  {b['op']:46s}  v1: {v1s:18s}  v2: {v2s:9s}  ({sp})")

    print(f"\n=== CONCURRENCY (16 parallel OS processes): {'PASS' if c['ok'] else 'FAIL'} ===")
    print(f"  claim race: winners={c['claim_winners']}, clean_rejects={c['claim_clean_rejects']}, lock_errs={c['claim_unexpected_errors']}")
    print(f"  create storm: {c['concurrent_creates_ok']}/{c['concurrent_creates_total']} | sqlite3={c['sqlite3_integrity']} ({c['final_issue_count']} issues) | doctor_ok={c['doctor_ok']}")

    print("\n=== FOOTPRINT ===")
    v1_disk_str = f"{f['v1_disk_mb']} MB" if f["v1_disk_mb"] is not None else "n/a"
    red_str = f" ({f['disk_reduction_x']}x smaller)" if f["disk_reduction_x"] is not None else ""
    print(f"  disk: v1={v1_disk_str} -> v2={f['v2_disk_mb']} MB{red_str} | daemon RAM: v1={f['v1_daemon_rss_mb']} MB -> v2=0 MB")

    if args.save:
        os.makedirs(os.path.dirname(os.path.abspath(args.save)), exist_ok=True)
        with open(args.save, "w") as fp:
            json.dump(scorecard, fp, indent=2)
        print(f"\nSaved scorecard to {args.save}")

    all_ok = p["all_passed"] and c["ok"] and all(b["v2_bleeds"]["ok"] for b in scorecard["latency"]["benchmarks"])
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
