# Triggered Mode: Brownfield / Existing Codebase Modernization

*Load at Stage 1 whenever an existing repository, running application, or legacy
database is present. Never design in a vacuum—ground every decision in codebase
evidence first.*

---

## 1. Stage-0 Evidence Audit (Before Changing Any Architecture)

Inspect the existing repository and running environment to build a factual
baseline (mark unobserved runtime items `[Unverified]` until measured):

1. **System Inventory:** Entrypoints, services, background jobs, cron tasks,
   datastores, caches, queues, external APIs/webhooks, and hosting targets.
2. **Dependency & CVE Scan:** Runtime versions (EOL check), lockfiles, known
   critical CVEs, and license scan (flag AGPL/SSPL/GPL risks).
3. **Data & Schema Audit:** Table counts, missing indexes/foreign keys, largest
   tables, ephemeral local-disk writes, backup & migration status.
4. **Coupling & Tech-Debt Map:** Shared DB tables across modules, god files,
   hardcoded secrets, missing timeouts, synchronous slow calls on web threads.
5. **Baseline Metrics & Tests:** Existing test coverage, current p50/p95 latency,
   error rate, DB CPU/connections, and current monthly bill.

---

## 2. Non-Negotiable Brownfield Rules

- **No Big-Bang Rewrites (Default Rule):** Rewriting a working production system
  from scratch almost always doubles schedule and introduces regressions.
  Require explicit client sign-off + strong justification before ever approving
  a full rewrite.
- **Observability Before Refactoring:** Instrument structured logs, error
  tracking, and baseline latency/error metrics *before* touching critical paths
  so you can prove parity.
- **Characterization Tests First:** Lock existing external behavior with API /
  integration tests before refactoring internals.
- **Zero-Downtime Migration Discipline:** Every schema or infra cutover must
  support rollback without data loss.

---

## 3. Safe Modernization Patterns (Pick the Simplest That Fits)

| Pattern | Use When | Rollback Mechanism |
|---|---|---|
| **In-Place Hardening** *(Default first)* | Monolith is fundamentally sound; needs pooling, indexes, S3 uploads, CI/CD, alerts, backups | Standard app deploy rollback |
| **Branch-by-Abstraction** | Replacing an internal subsystem (e.g., auth library, payment SDK, search engine) | Feature flag switches back to old adapter |
| **Strangler Fig** | Incrementally replacing legacy endpoints behind a reverse proxy / API gateway | Route traffic back to legacy origin at proxy |
| **Dual-Write + Shadow Read** | Migrating from legacy DB/storage to a new datastore without downtime | Keep legacy DB primary until 100% parity verified |
| **Shadow / Dark Traffic** | Validating a new high-risk service under real production read load | Zero user impact; discard shadow responses |

---

## 4. Brownfield Cutover Checklist (Feeds Stage 10 PRR)

- [ ] Baseline metrics (p95 latency, error rate, throughput, cost) recorded `[Verified]`
- [ ] Critical CVEs and committed secrets triaged/rotated
- [ ] Strangler seam or abstraction boundary defined in `03-ARCHITECTURE.md`
- [ ] Backfill + parity verification script tested on staging copy of production data
- [ ] Instant kill-switch / route-back plan rehearsed prior to traffic cutover
- [ ] Legacy deprecation & cleanup date scheduled (prevent permanent dual-maintenance)
