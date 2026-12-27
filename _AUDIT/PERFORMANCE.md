# Performance Audit — bleeds

> Speed, bundle size, queries, rendering, and runtime efficiency

**Last Updated:** 2026-12-27
**Score:** 9.6/10
**Status:** Verified

---

## Executive Summary

Single 5.58 MB native Blood binary (25.8x smaller than 144.2 MB bd+Dolt) with 0 MB resident daemon RAM. Cold-start latency on an 80-issue repo measures 4.9-9.5 ms across version, prime, status, ready, list, export, and Work Lanes analysis, with 16-process concurrent claim races passing with 0 lock errors.

---

## Findings

_No open issues recorded._

---

## Recommendations

- Re-run `just eval` after any SQLite schema or query change to guard sub-10ms cold-start latency.

---

## Audit History

| Date | Summary |
|------|---------|
| 2026-12-27 | Score 9.6/10 · 0 findings · Verified |
