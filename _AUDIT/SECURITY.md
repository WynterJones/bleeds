# Security Audit — bleeds

> OWASP posture, secrets hygiene, and dependency vulnerabilities

**Last Updated:** 2026-12-27
**Score:** 9.5/10
**Status:** Clean

---

## Executive Summary

0 secrets or credentials found across the repository. Capability boundaries are compiler-pinned to [.Clock, .Fs, .Stdio], all SQLite queries use parameterized bindings, JSONL imports validate syntax/types inside rolled-back transactions, and --readonly prevents writes even on chmod 0555 mounts. All hardcoded local paths and private repo references scrubbed ahead of public release.

---

## Findings

_No open issues recorded._

---

## Recommendations

- Keep bsqlite dependency capabilities pinned strictly to [.Clock, .Fs, .Stdio] (zero network or TLS).
- Preserve strict --readonly enforcement and atomic temp-file writes across all storage mutations.

---

## Audit History

| Date | Summary |
|------|---------|
| 2026-12-27 | Score 9.5/10 · 0 findings · Clean |
