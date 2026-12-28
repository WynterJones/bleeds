# VERIFY — bleeds v0.2.0

## Verification Summary
- **Compiler & Lint:** `blood check` PASS, `blood lint` **0 findings** across all modular Blood sources (`model.blood`, `graph.blood`, `lanes.blood`, `store/{db,core,query,mutate,meta,sync,diag}.blood`, `cli/{util,system,read,write,meta}.blood`, `main.blood`, `bleeds_tests.blood`).
- **Unit & Integration Tests:** `blood test` **7/7 PASS** (pure DAG tests, full `bsqlite` + linear `std.sys.Fs.Lock` lifecycle on `std.sys.MemFs` + `std.sys.Clock.Fixed`, real `TempDir` atomic bootstrap, `--readonly` guard, lossless NDJSON round-trip, trailing-garbage & bad-field-type JSONL rollback).
- **Property / Fuzz Tests:** `blood test --fuzz 200 -k fuzz` **400/400 PASS** (DAG acyclicity / ready-blocked disjointness / summary invariants + lane `paths_overlap` reflexivity & symmetry).
- **Drop-In Parity & Stress Eval (`evals/run-eval.py`):** **21/21 parity groups PASS + 16-process concurrency PASS + 8/8 latency benchmarks PASS**, verifying:
  - Claude Code hooks (`prime` silent exit 0 outside repo, memory/status injection inside repo)
  - Farmwork (`init --quiet`, `dolt remote list`, `ready --lanes --json`)
  - Read-only streaming export (`export --allow-stale --readonly`) and fleet report flags (`list --all --json --flat -n 0 --readonly -q`)
  - Linked git worktrees sharing primary repo `.bleeds/bleeds.db`
  - 12-process concurrent atomic bootstrap + strict `--readonly` no-write guard (verified on `chmod 0555` directory + `0444` DB)
  - 16-process concurrent claim race (1 winner, 15 clean `already claimed` rejects, 0 lock errors) + 16/16 concurrent creates + `sqlite3 PRAGMA integrity_check == ok` + `doctor == ok`
  - Hardening regressions: `.bleeds/.gitignore` auto-append for `bleeds-backup/`, `--force=false`, `--claim=false`, `--all=false`, `--write-issues-jsonl=false`, `--readonly hooks run pre-commit` blocked, `--body-file -` stdin, self-dep rejection on `create --deps`, self & 2-hop parent cycle rejection on `update --parent`, expired `defer_until` (both `open` and `deferred` statuses), `--defer tomorrow` / `+2d` strictly in future / oversized `+50000000d` & freeform rejection, pinned non-blocking deps, epic-child & grandchild (`ep -> gch`) non-deadlock, comma-separated `--status`/`--label`/`--add-label`/`--remove-label`, escaped `backup status --json`, `stale --status`/`-n`, `graph --all`, `types` (`decision`), `dep list --direction up`, `dep tree`, `dep add --blocked-by`, `BEADS_DIR` on `init` & `status`, `init` over legacy JSONL, and recovery choosing the freshest JSONL source by `updated_at` + issue count.

## Explicit Scope & Non-Goals (Honest Boundaries vs Upstream Dolt Beads 0.60)
- **Not supported (by design — local SQLite scope):**
  - Dolt SQL server replication (`dolt push/pull/remote`), branch-level Dolt SQL merges, and server administration commands.
  - Unsupported upstream commands: `edit`, `config`, `epic`, `defer`, `query`, `todo`, `gate`, `mol`, `swarm`, `duplicate`, `supersede`, `rename`, `sql`, `dep cycles`, and `dep relate` (use `create -t epic`, `update --defer`, `children`, `doctor`, and `sqlite3 .bleeds/bleeds.db`).
  - Unsupported upstream filters: `--label-any`, `--no-assignee`, and date/priority range filters.
  - Compatibility no-op flags (accepted without error, not persisted/applied): `--sort`, `--estimate`/`-e`, `reopen --reason`, `export --allow-stale`, `close --session`/`--suggest-next`.
  - Unused optional Dolt metadata fields (`due_date`, `external_ref`, `spec_id`, arbitrary JSON `metadata`).
- **Read-only lock tradeoff:** `--readonly` intentionally skips creating a `.lock` sentinel file and opens SQLite read-only (`bsqlite.Database.open`) so queries work on read-only filesystems without modifying disk.
- **Safe Rollback:** When installed via `install.sh --as-bd`, any existing non-bleeds `bd` binary or symlink is moved to `~/.local/bin/bd-dolt` (if `bd-dolt` does not already exist) and Dolt's `.bleeds/backup/` is never overwritten.
