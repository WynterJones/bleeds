# IKIGAI — bleeds

**One-liner:** `bleeds` (Blood + Beads) is a zero-daemon, pure-Blood (`bsqlite`) drop-in replacement for `bd` (Beads) built for fast, deterministic, multi-agent task tracking.

## Why it exists
- Upstream `bd 0.60.0` drags in a 33 MB Go binary + 111 MB Dolt binary + a 144+ MB RAM background SQL server + fragile shell-wrapper workarounds, paying 160–820 ms per command (~600–1600 ms for composite `ready` flows) and occasionally hanging `bd init` on Dolt server contention.
- Across typical developer repositories, local issue counts sit between 0 and 100 issues per repo.
- `bleeds` replaces the entire local stack with one ~5.6 MB pure-Blood native binary backed by pure-Blood SQLite 3 (`bsqlite`) and Blood's linear OS locks (`std.sys.Fs.Lock`), delivering ~4–10 ms cold-start operations, zero background daemons, built-in Work-Lane overlap analysis, and full drop-in compatibility with Claude Code hooks (`bd prime`), `export --allow-stale --readonly`, Farmwork (`farmwork_beads`), fleet status scripts, and repo git hooks (`bd hooks run`).

## Non-goals
- No Dolt SQL branching, remote Dolt push/pull, or multi-machine Gas Town federation.
- No interactive `$EDITOR` flows (`bd edit` stays intentionally unsupported for agents).
- Stays strictly within the Blood pre-alpha boundary: local non-TLS CLI + SQLite file storage.
