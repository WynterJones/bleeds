#!/usr/bin/env python3
"""Safely migrate local .bleeds/.beads repositories to .bleeds/bleeds.db with count verification.

Never deletes existing Dolt data or backups. Captures live `bd` exports when available
so any unbacked-up Dolt changes are preserved inside `.bleeds/bleeds.db`.

Usage:
  python3 scripts/migrate-repos.py --root ~/projects --dry-run
  python3 scripts/migrate-repos.py --root ~/projects
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def resolve_default_bleeds() -> str:
    local_bin = REPO_ROOT / "bleeds"
    if local_bin.exists():
        return str(local_bin)
    return shutil.which("bleeds") or "bleeds"


def resolve_default_bd() -> str | None:
    return shutil.which("bd-dolt") or shutil.which("bd")


def find_beads_repos(root: pathlib.Path) -> list[pathlib.Path]:
    found = sorted({p.parent for p in (*root.glob("*/.bleeds"), *root.glob("*/*/.bleeds"), *root.glob("*/.beads"), *root.glob("*/*/.beads")) if p.is_dir()})
    return [r for r in found if r.resolve() != REPO_ROOT.resolve()]


def run(cmd: list[str], cwd: str | None = None, timeout: int = 10) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)


def migrate_repo(
    repo: pathlib.Path,
    bleeds_bin: str,
    bd_bin: str | None,
    dry_run: bool = False,
) -> dict:
    beads_dir = repo / ".bleeds" if (repo / ".bleeds").is_dir() else repo / ".beads"
    db_path = beads_dir / "bleeds.db"
    backup_dir = beads_dir / "backup"
    backup_issues = backup_dir / "issues.jsonl"
    root_issues = beads_dir / "issues.jsonl"

    # 1. Try live Dolt export first when legacy bd is present
    live_lines: list[str] = []
    source = "empty"
    if bd_bin:
        try:
            r = run([bd_bin, "export"], cwd=str(repo), timeout=8)
            if r.returncode == 0:
                lines = [line for line in r.stdout.splitlines() if line.strip()]
                if lines:
                    live_lines = lines
                    source = "dolt_export"
        except Exception:
            pass

    # 2. Fallback to backup/issues.jsonl or issues.jsonl
    expected_issues = len(live_lines)
    if not live_lines and backup_issues.exists():
        b_lines = [line for line in backup_issues.read_text(errors="replace").splitlines() if line.strip()]
        expected_issues = len(b_lines)
        source = "backup_dir" if b_lines else "empty"
    elif not live_lines and root_issues.exists():
        r_lines = [line for line in root_issues.read_text(errors="replace").splitlines() if line.strip()]
        expected_issues = len(r_lines)
        source = "root_jsonl" if r_lines else "empty"

    if dry_run:
        return {"repo": repo.name, "source": source, "expected": expected_issues, "status": "dry_run"}

    prefix = ""
    cfg_jsonl = backup_dir / "config.jsonl"
    if cfg_jsonl.exists():
        for line in cfg_jsonl.read_text(errors="replace").splitlines():
            try:
                obj = json.loads(line)
                if obj.get("key") == "issue_prefix" and obj.get("value"):
                    prefix = str(obj["value"])
                    break
            except Exception:
                pass
    if not prefix:
        prefix = "".join(c for c in repo.name.lower() if c.isalnum())[:6] or "bd"

    r_init = run([bleeds_bin, "--db", str(db_path), "init", "--prefix", prefix, "--quiet"], cwd=str(repo), timeout=10)
    if r_init.returncode != 0:
        return {"repo": repo.name, "source": source, "expected": expected_issues, "status": "error", "error": r_init.stderr.strip()}

    if backup_issues.exists() and backup_issues.stat().st_size > 0:
        r_b = run([bleeds_bin, "--db", str(db_path), "import", str(backup_dir), "--json"], cwd=str(repo), timeout=15)
        if r_b.returncode != 0:
            return {"repo": repo.name, "source": source, "expected": expected_issues, "status": "error", "error": r_b.stderr.strip()}

    if live_lines:
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as tf:
            tf.write("\n".join(live_lines) + "\n")
            tmp_path = tf.name
        try:
            r_l = run([bleeds_bin, "--db", str(db_path), "import", tmp_path, "--json"], cwd=str(repo), timeout=15)
            if r_l.returncode != 0:
                return {"repo": repo.name, "source": source, "expected": expected_issues, "status": "error", "error": r_l.stderr.strip()}
        finally:
            os.unlink(tmp_path)
    elif source == "root_jsonl":
        r_r = run([bleeds_bin, "--db", str(db_path), "import", str(root_issues), "--json"], cwd=str(repo), timeout=15)
        if r_r.returncode != 0:
            return {"repo": repo.name, "source": source, "expected": expected_issues, "status": "error", "error": r_r.stderr.strip()}

    r_st = run([bleeds_bin, "--db", str(db_path), "status", "--json"], cwd=str(repo), timeout=10)
    r_doc = run([bleeds_bin, "--db", str(db_path), "doctor", "--json"], cwd=str(repo), timeout=10)
    actual = json.loads(r_st.stdout)["summary"]["total_issues"] if r_st.returncode == 0 else -1
    doc_ok = json.loads(r_doc.stdout).get("ok", False) if r_doc.returncode == 0 else False
    ok = actual >= expected_issues and doc_ok
    return {
        "repo": repo.name,
        "source": source,
        "expected": expected_issues,
        "actual": actual,
        "doctor_ok": doc_ok,
        "status": "ok" if ok else "mismatch",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Migrate .bleeds/.beads repositories to .bleeds/bleeds.db")
    ap.add_argument("--root", default=".", help="Parent directory containing repositories (default: cwd)")
    ap.add_argument("--bleeds-bin", default=resolve_default_bleeds(), help="Path to bleeds binary")
    ap.add_argument("--bd-bin", default=resolve_default_bd(), help="Optional legacy bd binary for live export")
    ap.add_argument("--dry-run", action="store_true", help="Inspect repositories without writing databases")
    args = ap.parse_args()

    root = pathlib.Path(args.root).expanduser().resolve()
    repos = find_beads_repos(root)
    print(f"Found {len(repos)} .bleeds/.beads repositories under {root}")
    ok_n = 0
    err_n = 0
    total_issues = 0
    for repo in repos:
        res = migrate_repo(repo, bleeds_bin=args.bleeds_bin, bd_bin=args.bd_bin, dry_run=args.dry_run)
        if res["status"] in ("ok", "dry_run"):
            ok_n += 1
            total_issues += res.get("actual", res.get("expected", 0))
            if res.get("actual", res.get("expected", 0)) > 0:
                print(f"  [OK] {res['repo']:32s} source={res['source']:11s} issues={res.get('actual', res['expected'])}")
        else:
            err_n += 1
            print(f"  [ERR] {res['repo']}: {res}")
    print(f"\nSummary: {ok_n}/{len(repos)} ok, {err_n} errors, {total_issues} total issues verified")
    return 0 if err_n == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
