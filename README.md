# bleeds

**A 5.6 MB pure-Blood local SQLite task graph for AI coding agents — drop-in replacement for Beads (`bd`), zero background daemon.**

Website, interactive demo, and docs: **[bleeds.wynter.ai](https://bleeds.wynter.ai)**

## Why bleeds?

AI coding agents lose track of multi-step work across sessions, compactions, and parallel branches. Beads (`bd`) solves that with a repo-local task graph, but upstream `bd 0.60` bundles a 33 MB Go CLI + 111 MB Dolt binary + a resident `dolt sql-server` daemon (~140–585 MB RAM).

`bleeds` keeps the exact repo-local `.bleeds/` workflow and CLI contract while replacing Dolt with pure-Blood SQLite 3 (`bsqlite`) and compiler-checked linear OS file locks (`std.sys.Fs.Lock`):

| Metric | `bd 0.60` + Dolt | `bleeds` (`bsqlite`) | Delta |
| --- | ---: | ---: | ---: |
| Binary footprint | 144.2 MB | **5.58 MB** | **25.8× smaller** |
| Background daemon RAM | 140–585 MB | **0 MB** | **Zero daemon** |
| `status --json` (80-issue repo) | ~315 ms | **~4.7 ms** | **~65× faster** |
| `ready --limit 25 --json` | ~300 ms | **~4.6 ms** | **~65× faster** |
| Composite `ready + lanes` | ~630 ms | **~4.8 ms** | **~130× faster** |
| 16-process concurrent `claim` | — | **1 winner / 15 clean rejects / 0 lock errors** | Atomic CAS |

## Quick Install

### npm (macOS Apple Silicon & Linux x86_64 native binary)

```sh
npm install -g bleeds
```

### Shell script (macOS Apple Silicon)

```sh
curl -fsSL https://bleeds.wynter.ai/install.sh | sh
```

To also wire `bd` as a drop-in symlink (safely backing up any existing `bd` to `~/.local/bin/bd-dolt` without touching `.bleeds/dolt/` or `.bleeds/backup/`):

```sh
curl -fsSL https://bleeds.wynter.ai/install.sh | sh -s -- --as-bd
```

### Build from source (requires the `blood` toolchain)

```sh
git clone https://github.com/WynterJones/bleeds.git
cd bleeds
just build
just install
```

## Quick Start

```sh
# Initialize .bleeds/bleeds.db inside any repo
bleeds init --prefix app

# Create tasks with priorities, epics, dependencies, and parallel Work Lanes
bleeds create "Ship OAuth callback" -t feature -p P1 --lane auth --paths "src/auth/**"
bleeds create "Add callback tests" -t task -p P1 --deps blocks:app-1a2b

# Ask what is unblocked and safe to parallelize
bleeds ready --lanes --json

# Atomically claim a task across concurrent agents
bleeds update app-1a2b --claim --actor claude --json

# Close work and persist cross-session project memory
bleeds close app-1a2b --reason "Merged and verified"
bleeds remember "Auth callback validates PKCE state before token exchange" --key auth-pkce
bleeds prime
```

## Drop-In Compatibility

- **Claude Code hooks:** `bd prime` exits silently with code `0` outside `.bleeds/` repos and injects status, ready tasks, and persistent memories inside repos.
- **Git worktrees:** Linked git worktrees automatically resolve and share the primary repository's `.bleeds/bleeds.db`.
- **Legacy JSONL auto-bootstrap:** Opening a repo that has `.bleeds/backup/issues.jsonl` or `.bleeds/issues.jsonl` atomically imports the freshest source into `.bleeds/bleeds.db` (while `--readonly` strictly refuses writes and works on `0555` read-only mounts).
- **Safe backups:** `bleeds backup` writes JSONL snapshots to `.bleeds/bleeds-backup/` (auto-added to `.bleeds/.gitignore`) and never overwrites Dolt's `.bleeds/backup/`.
- **Explicit non-goals:** See [`VERIFY.md`](./VERIFY.md) for the exact scope boundaries vs upstream Dolt Beads (`dolt push/pull`, `$EDITOR` interactive editing, etc.).

## Architecture

Every Blood module stays focused, capability-pinned (`[.Clock, .Fs, .Stdio]`), and under 650 lines:

- `model.blood` — Pure data models (`@derive(std.Json)`), typed `BeadsError`, validators, priority parser.
- `graph.blood` — Pure (`needs {}`) DAG cycle detection, deferral & ancestor blocking, ready/blocked/summary calculations.
- `lanes.blood` — Pure (`needs {}`) Work Lanes path normalization and double-star glob overlap analyzer.
- `store/db.blood` — Linear `std.sys.Fs.Lock` guards, `bsqlite` schema, git worktree discovery, atomic JSONL bootstrap.
- `store/core.blood` — Row loaders, base-36 ID generation, `init`, `where`, `create`.
- `store/query.blood` — `list`, `show`, `status`, `ready`, `blocked`, `children`, `search`, `count`.
- `store/mutate.blood` — Atomic `claim`, `update`, `close`, `reopen`, `delete`, `dep`.
- `store/meta.blood` — Labels, comments, persistent memories, and project KV store.
- `store/sync.blood` — Strict transactional JSONL `import`, lossless NDJSON `export`, atomic `backup`.
- `store/diag.blood` — `doctor`, `stale`, and `graph`.
- `cli/{util,system,read,write,meta}.blood` & `main.blood` — Flag parser and subcommand dispatch.
- `bleeds_tests.blood` — Unit, deterministic `MemFs` + `Clock.Fixed`, `TempDir`, and Tape fuzz tests.
- `evals/run-eval.py` + `evals/fixture.py` — Portable parity, 16-process concurrency, and 80-issue benchmark suite.

## Development & Verification

```sh
just check   # blood check
just lint    # blood lint (0 findings)
just test    # unit + MemFs + TempDir tests
just fuzz    # 400 coverage-guided Tape fuzz cases
just build   # release binary ./bleeds
just eval    # portable parity, concurrency, and 80-issue benchmark suite
```

Environment variables are optional and documented in [`.env.example`](./.env.example).

## Rollback

If you installed with `--as-bd`, your previous `bd` binary is preserved at `~/.local/bin/bd-dolt` and existing `.bleeds/dolt/` + `.bleeds/backup/` directories remain untouched.

## License

[MIT](./LICENSE)
