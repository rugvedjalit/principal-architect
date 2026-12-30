# Stage 2: Workload Profiling, SLOs, Capacity Math & Unit Economics

**Goal:** Turn Stage 1 plain-English answers into concrete numbers, classify the
project Tier (1 / 2 / 3), identify the first bottleneck, and sanity-check
preliminary unit economics (cost per 1,000 active users).

**Tool:** Run `python3 scripts/capacity_estimator.py` with gathered inputs.

---

## Step 2.1 — Derive Capacity Ranges (Never Single-Point False Precision)
Run `capacity_estimator.py` to produce **Low / Expected / Burst (5×–10×)** ranges:
- **Traffic:** Average RPS, Peak RPS, Burst RPS, Read/Write ratio.
- **Storage Growth:** Structured DB GB (Year 1 & Year 3) + Object/Media GB (Year 1 & Year 3).
- **Bandwidth / Egress:** Monthly GB/TB transferred (separating API JSON vs. media/downloads).
- **Concurrency & Connections:** Estimated concurrent active users, DB connection
  pool requirement, and background worker concurrency.
- **Bottleneck Identification:** State plainly what breaks first at 10× load
  (e.g., DB read CPU, DB connections, egress bill, worker backlog, or LLM tokens).

## Step 2.2 — Set Explicit SLOs, RPO & RTO
Translate the user's downtime/data-loss tolerance into realistic targets:

| Tier | Typical Availability SLO | RPO (Max Data Loss) | RTO (Max Recovery Time) |
|---|---|---|---|
| **Tier 1 (MVP)** | 99.0% – 99.5% | ≤ 24 hours (daily) or ≤ 15 min (managed PITR) | ≤ 4 hours |
| **Tier 2 (Growth / SaaS)** | 99.9% (~43 min/mo) | ≤ 5 minutes (PITR) | ≤ 1 hour |
| **Tier 3 (Scale / Regulated)** | ≥ 99.95% (~22 min/mo) | ≤ 1 minute (sync/near-sync) | ≤ 15 minutes |

Also define **p95 API latency targets** (e.g., reads < 200ms, writes < 400ms,
AI TTFT < 1.5s) and label all targets `[Assumed]` until verified by load tests.

## Step 2.3 — Classify Project Tier (1, 2, or 3)
Assign Tier based on **actual scale, team size, revenue criticality, and
compliance**—not ambition:
- **Tier 1 (MVP / Early):** Solo–3 devs, <10K DAU, pre-PMF or internal tool.
- **Tier 2 (Production / Growth):** 3–15 devs, 10K–500K DAU, revenue-critical B2B/B2C.
- **Tier 3 (High-Scale / Regulated):** >15 devs, >500K DAU, strict SLA/HIPAA/PCI/multi-region.

## Step 2.4 — Preliminary Unit Economics & Margin Check
- Compute estimated **infra cost per 1,000 MAU** at **1× (Launch)**, **10×**,
  and **100×** (including AI token costs if AI Mode is active).
- Flag early if free-tier users, media egress, or LLM tokens threaten gross
  margin (require quotas, caching, or zero-egress storage right away).

## Exit Deliverable
- Draft `02-CAPACITY-MODEL.md` using [../templates/02-capacity-model.md](../templates/02-capacity-model.md).
- Mark all cost/traffic figures with assumptions, date, and `[Assumed]` status.
