# DESIGN — bleeds & bleeds.wynter.ai

## 1. CLI Architecture (`bleeds`)
- `model.blood` — Pure data structs (`@derive(std.Json)`), typed `BeadsError`, validators, priority parser (`0..4` and `P0..P4`), `GraphOutput`. Zero effects.
- `graph.blood` — Pure (`needs {}`) DAG cycle detection (`would_create_cycle`, `has_cycle`), deferral and ancestor blocking, ready-set computation, blocked-issue discovery, and summary & epics-eligible counts.
- `lanes.blood` — Pure (`needs {}`) deterministic Work Lanes path normalization, double-star glob overlap analysis (`paths_overlap`), and `analyze_lanes`.
- `store/db.blood` — Linear OS locking (`std.sys.Fs.Lock`), `ReadLockGuard`, `bsqlite` schema & opens, linked git worktree `commondir` discovery, `.bleeds/.gitignore` auto-guard, and atomic temp-DB bootstrap + rename.
- `store/core.blood` — Shared row loaders, base-36 ID generation, `store_init`, `store_where`, `store_create`.
- `store/query.blood` — Read queries (`store_list`, `store_show_many`, `store_status`, `store_ready`, `store_blocked`, `store_children`, `store_search`, `store_count`, `store_count_by`).
- `store/mutate.blood` — Atomic transactional mutations (`store_claim`, `store_update_many`, `store_close_many`, `store_reopen_many`, `store_delete_many`, `store_dep_add`, `store_dep_rm`, `store_dep_list`).
- `store/meta.blood` — Labels, comments, persistent memories, and project KV store.
- `store/sync.blood` — Strict transactional JSONL `import`, lossless NDJSON `export`, and atomic `.bleeds/bleeds-backup/` snapshots.
- `store/diag.blood` — `store_doctor`, `store_stale`, and `store_graph`.
- `cli/{util,system,read,write,meta}.blood` & `main.blood` — Drop-in `bd` flag parser (`--flag value`, `--flag=value`, attached short flags `-n0`/`-p1`/`-tbug`, `--body-file`, `--stdin`) and subcommand dispatch.
- `bleeds_tests.blood` — Deterministic unit tests, `bsqlite` on `std.sys.MemFs` + `std.sys.Clock.Fixed`, real `TempDir` persistence & migration tests, and Blood Tape coverage-guided fuzz tests.
- `evals/run-eval.py` + `evals/fixture.py` — Portable parity, latency, footprint, and 16-process concurrency scorecard (optional head-to-head v1 `bd-dolt` comparison when present).

---

## 2. Website Surface: `https://bleeds.wynter.ai` (PS2 Psychoscript Direct-Response Multi-Page Site)

### Aesthetic & Narrative Direction
- **Theme:** PlayStation 2 Hardware Noir meets Psychoscript Scroll Escalation.
- **Act 0–1 (Normal Surface):** Crisp 2001 obsidian Sony hardware brochure — deep obsidian-indigo surfaces (`#05070e`, `#0b0f1a`, `#101524`), high-contrast off-white ink (`#f4f6fb`), crimson crystal CTA (`#e11d48`), sparse PS2 cyan hardware accents (`#38bdf8`). Immediately clear to someone who has never heard of Beads or an AI agent task tracker.
- **Acts 2–4 (Psychoscript Escalation):** As the visitor scrolls, CSS scroll-driven animations + a compositor-only `--psycho` variable (0.0 → 1.0) bend the page into surreal PS2 BIOS crystal towers, a Red Screen of Death shattering the 144 MB Dolt monolith, and a zero-gravity crimson cosmos with an interactive 16-agent Claim Race simulator — while text remains 100% crisp, high-contrast, readable, and instant to pause via the visible **Calm Mode** header toggle or `prefers-reduced-motion: reduce`.
- **Act 5 (Direct-Response Finale):** Snaps cleanly back to sharp obsidian clarity for the one-line installer, copyable `AGENTS.md` prompt, and multi-page deep links (`/vs-beads/`, `/docs/`, `/agents/`).

### Palette & Typography Tokens (OKLCH + Hex)
- `--surface`: `#05070e` (`oklch(0.13 0.02 260)`)
- `--band`: `#0b0f1a` (`oklch(0.17 0.025 260)`)
- `--card`: `#101524` (`oklch(0.20 0.03 260)`)
- `--ink`: `#f4f6fb` (`oklch(0.97 0.008 260)`)
- `--muted`: `#9ca6bd` (`oklch(0.72 0.03 260)`)
- `--cta`: `#e11d48` (`oklch(0.58 0.23 16)`)
- `--cta-2`: `#c20038`
- `--accent`: `#38bdf8` (`oklch(0.76 0.14 228)`)
- `--line`: `rgba(148, 163, 184, 0.16)`
- **Display Font:** `Barlow Condensed` (700/800, tight tracking)
- **Body Font:** `Barlow` (400/500/600)
- **Code / Terminal Font:** `JetBrains Mono` / `ui-monospace`

### Multi-Page Architecture
- `/` — Full PS2 Psychoscript narrative, interactive `<cels-player>` hero, 45s kinetic typography film inside bespoke PS2 DVD/Memory-Card player, beginner explanation, live 16-agent race simulator, Beads vs Bleeds comparison, one-line installer.
- `/vs-beads/` — Deep technical comparison (Beads Dolt vs Bleeds SQLite), reproducible benchmark methodology, honest trade-offs, and safe migration/rollback commands.
- `/docs/` — Complete install guide (macOS arm64 curl installer, `--as-bd`, Blood source build), full command reference, SQLite schema/interop, worktree behavior, FAQ.
- `/agents/` — Ready-to-paste `AGENTS.md` / `CLAUDE.md` prompt, Claude Code `SessionStart`/`PreCompact` hook JSON, Farmwork Work Lanes guide, JSON schemas, and `/llms.txt` reference.
- `/terms/` & `/privacy/` — Clean standalone legal pages.

### Quality Checklist (`marketing` surface)
- Zero horizontal overflow at 375px, 768px, and 1440px (`scrollWidth <= clientWidth`).
- Centered headings and subheadlines use `text-wrap: balance` with zero orphan single-word last lines.
- Body and primary CTA contrast >= 4.5:1 (`#ffffff` on crimson `#be123c -> #9f1239`, ~6.6:1).
- Header nav uses accessible popover mobile menu, solid filled tactile active nav buttons (zero bottom-border accent bars), `Calm Mode` toggle (`white-space: nowrap`), and a large `-3deg` overhanging transparent `BLEEDS` sticker logo (`width: clamp(220px, 22vw, 308px)` desktop) breaking across the fixed-height header hairline with zero layout overlap.
- `break header_actions.covered on .brand-sticker because the -3deg overhanging BLEEDS sticker intentionally breaks across the fixed-height header bottom hairline`
- Interactive `<cels-player>` hero includes real `<img fetchpriority="high">` poster fallback with `contain: layout size` (CLS = 0) and updates inspector card on node clicks.
- 45s typography video player uses `preload="none"`, explicit `1280x720` dimensions, working chapter scrub/play/mute/speed controls, and full text transcript.
- Psychoscript scroll effects animate compositor-only properties and stop cleanly under Calm Mode or `prefers-reduced-motion: reduce`.
- `<wynter-ecosystem theme="dark">` renders directly above quiet single-row footer containing `"Created by Wynter Jones"` and `https://wynter.ai/assets/logo-c846ad1b.png` (`target="_blank" rel="noopener noreferrer"`).
- Zero console errors, zero failed network requests, zero eyebrow clutter, zero leaked internal dev states or banned buzzwords.
