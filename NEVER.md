# NEVER — bleeds

1. **Never lose or corrupt issues during multi-agent concurrency:** Every read uses a linear `.Shared` lock and every write uses a linear `.Exclusive` lock (`std.sys.Fs.lock_path_within`) + `BEGIN IMMEDIATE` transaction, releasing DB then lock in LIFO order.
2. **Never allow dependency cycles:** Every `dep add` (type `blocks`) and `import` rejects cycles via pure graph reachability (`would_create_cycle` / `has_cycle`).
3. **Never allow double-claims:** Atomic `claim` / `update --claim` rejects claiming an issue already `in_progress` by another actor or `closed`.
4. **Never break Claude, Build, Farmwork, Dream Engine, or Git hooks:** `prime`, `export` (stdout NDJSON w/ `--allow-stale --readonly`), `list` (`--all --flat -n 0 --readonly -q`), `backup`/`sync`, `hooks run`, and `dolt remote list` must all honor their exact contracts.
5. **Never spawn background daemons or require Dolt:** Zero resident processes, zero network calls (`bsqlite` caps pinned to `[.Clock, .Fs, .Stdio]`).
6. **Never drop data on cutover:** Snapshot/migrate live Dolt repos and preserve `~/.local/bin/bd-dolt` before swapping `~/.local/bin/bd`.
