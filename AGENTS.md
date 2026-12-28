# bleeds — Agent Instructions

This is a **Blood** package (`package.blood` + `.blood` files) using **Farmwork v3** (`.mcp.json` -> `farmwork mcp`), **Beads/Bleeds** (`.bleeds/`), and a maintained **`justfile`**.

## Blood Workflow
- Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
- Run `blood check`, `blood lint`, and `blood test` after edits (all auto-sync disk).
- Keep all `.blood` modules focused, capability-pinned (`[.Clock, .Fs, .Stdio]`), and under 700 lines.

## Farmwork v3 Rules
1. **Checklists = Humans & Big Picture (`_AUDIT/CHECKLIST.md`):** Keep concise (<=30 items) for standards, big plans, and future roadmap. Never put granular tasks in the checklist.
2. **Beads = Agents & Execution (`.bleeds/`):** Track active work and dependencies via `bd ready` -> claim -> close (or `farmwork_beads`).
3. **Plan first:** Save non-trivial specs to `_PLANS/` via `farmwork_plan` (`create`) before large edits.
4. **Maintain `justfile`:** Run `just --list` / `just check`; keep recipes synced when scripts change.
5. **Explicit state machines:** Model lifecycles with native types/enums and guarded transitions instead of loose boolean flag clusters.
6. **Verify before shipping:** Run `farmwork_gates` (`lint`, `test`, `build`, `security`), keep modules under 700 lines, preserve "why" comments, plant tangents in `_AUDIT/GARDEN.md`, and refresh `_AUDIT/FARMHOUSE.md` with `farmwork_audit`.

## Commands (`blood`)
- **Justfile:** `just --list` · `just check` · `just ready` · `just eval`
- **Lint:** `blood lint`
- **Test:** `blood test` (`just fuzz` for Tape fuzzing)
- **Build:** `blood build -o ./bleeds`
