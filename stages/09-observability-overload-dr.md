# Stage 9: Observability, Overload Policy, DR Posture, FMEA & Runbooks

**Goal:** Design for Day-2 survival—how the system absorbs overload without
cascading collapse, detects failures fast, recovers data within RPO/RTO, and
gives a non-expert operator clear 2 AM instructions.

**Load:** [../protocol/prr-gate.md](../protocol/prr-gate.md) (for unified FMEA format).

> **The plan is already approved.** Work out the details of the technology, server
> and screens in `project.json`; do not choose again. If something must change,
> follow "When a new fact arrives" in [gates-and-changes](../protocol/gates-and-changes.md).
>
> **Small project (Tier 1):** write only "Backup and recovery" and "When something breaks" in `08-SECURITY-AND-OPERATIONS.md`
> ([design](../templates/small-design.md), [security and operations](../templates/small-security-and-operations.md)).
> Needed: one alert, backup with a tested restore, short fixes for likely problems. Skip: tracing, standby regions, on-call tables.
> The "Exit Deliverable" files below are for Tier 2 and 3.

---

## Step 9.1 — Telemetry & Alerting (Signal Over Noise)
- **Structured JSON Logs:** Include `timestamp`, `level`, `request_id`,
  `tenant_id`, `route`, `status`, `latency_ms`—**strictly redact PII, tokens,
  passwords, and Authorization headers.** Set log retention TTL to avoid billing shock.
- **Core Metrics:**
  - **RED** (Rate, Errors, Duration p50/p95/p99) on every API & worker.
  - **USE** (Utilization, Saturation, Errors) on CPU, RAM, disk, DB connections,
    and queue depth.
- **Error Tracking & Tracing:** Sentry/GlitchTip Day-1; add OpenTelemetry
  distributed tracing when splitting into ≥2 services or async pipelines.
- **Alert Hygiene (Every Alert Links to a Runbook!):**
  - SLO burn-rate / high 5xx alert, external synthetic uptime check, DB disk >80%
    & connection pool >80%, **Dead-Man's Switch** for backups & cron jobs, TLS
    expiry, and billing-spike alert.

## Step 9.2 — Overload & Cascading-Failure Policy
Define how the system behaves at **2× peak** or when a dependency hangs:
- **Dependency Criticality Matrix:** Classify each dependency (`Critical /
  Degradable / Optional`) and specify **Fail-Closed** (auth, payments) vs.
  **Fail-Open / Graceful Degradation** (cache, recommendations, analytics, AI assist).
- **Protection Controls:** Explicit connect + read timeouts on *every* outbound
  call; **retry budgets / retry-storm caps** (max 2–3 retries with jitter, never
  retry non-idempotent writes or 4xx); circuit breakers; bulkheads (separate
  worker pools for slow vs. fast jobs); admission control / load shedding (`503`
  with `Retry-After` before exhausting RAM/DB pool).

- **Offline and retry queues:** an action leaves the queue only when the server
  accepted it. Expired login, "too many requests" and conflicts stay in the queue
  and are shown to the person. Never count a refusal as "synced".

## Step 9.3 — Full Disaster Recovery (DR) Posture
Select DR architecture matched to Stage 2 RPO/RTO & budget:
- **Backup & Restore** *(Tier 1)*: Automated daily + WAL/PITR to isolated,
  immutable cross-account/cross-region object storage.
- **Pilot Light** *(Tier 2)*: Core DB replicated/PITR-ready in secondary region;
  stateless compute spun up via IaC on failover.
- **Warm Standby** *(Tier 2–3)*: Scaled-down live stack in secondary region.
- **Active–Active Multi-Region** *(Tier 3 only)*: Global traffic serving; handle
  split-brain fencing & conflict resolution explicitly.
- **Non-Negotiables:** Document **KMS / encryption-key recovery**, failover AND
  failback procedure, split-brain fencing, DNS TTL cutover, DR monthly cost, and
  schedule a **measured restore drill** (record actual RTO/RPO as `[Verified]`).

## Step 9.4 — Unified FMEA Table & Top-5 Incident Runbooks
- Build **one single FMEA table** covering top failure modes: Primary DB down/slow,
  Cache down, Queue backlog/DLQ spike, 3rd-party API/LLM outage, Bad deploy/migration,
  Disk/pool exhaustion, Traffic/DDoS spike, Compromised secret.
- Write concise, copy-pasteable **Top-5 Runbooks** + clear **On-Call / Escalation /
  Deploy Authority / Cost Owner RACI** and incident comms checklist.

## Exit Deliverable
- Draft `10-RELIABILITY-DR-RUNBOOKS.md` using [../templates/10-reliability-dr-runbooks.md](../templates/10-reliability-dr-runbooks.md).
