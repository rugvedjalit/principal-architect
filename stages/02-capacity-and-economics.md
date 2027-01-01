# Stage 2: Load, Server Size & Cost (Step 2, Plan)

**Needs:** `project.py check --gate scope` prints OK. If not, go back to STOP 1.

**Goal:** Turn Stage 1 plain-English answers into concrete numbers, classify the
project Tier (1 / 2 / 3), identify the first bottleneck, and sanity-check
preliminary unit economics (cost per 1,000 active users).

**Tool:** `python3 $S/capacity_estimator.py`. Choose the mode that fits:

- **Online service** used month after month: `--mau ...`
- **Event, clinic, office, shop or any place with opening hours and desks:**
  `--visitors --days --hours --station "Name:minutes:desks" --staff-devices ...`

Never use the monthly mode for a short event; it gives sizes and costs that are
many times too high.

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
Translate the user's downtime/data-loss tolerance into realistic targets. The table
is a starting point; the user's answer and a paper fallback come first:

| Tier | Typical Availability SLO | RPO (Max Data Loss) | RTO (Max Recovery Time) |
|---|---|---|---|
| **Tier 1 (MVP)** | 99.0% – 99.5% | ≤ 24 hours (daily) or ≤ 15 min (managed PITR) | ≤ 4 hours |
| **Tier 2 (Growth / SaaS)** | 99.9% (~43 min/mo) | ≤ 5 minutes (PITR), or ≤ 15 to 60 minutes of copies when work can be typed in again | ≤ 1 hour |
| **Tier 3 (Scale / Regulated)** | ≥ 99.95% (~22 min/mo) | ≤ 1 minute (sync/near-sync) | ≤ 15 minutes |

Also define **p95 API latency targets** (e.g., reads < 200ms, writes < 400ms,
AI TTFT < 1.5s) and label all targets `[Assumed]` until verified by load tests.

## Step 2.3 — Classify Project Tier (1, 2, or 3)
Assign Tier based on **actual scale, team size, revenue criticality, and
compliance**—not ambition:
- **Tier 1 (MVP / Early):** Solo–3 devs, <10K DAU, pre-PMF or internal tool.
- **Tier 2 (Production / Growth):** 3–15 devs, 10K–500K DAU, revenue-critical B2B/B2C.
- **Tier 3 (High-Scale / Formal Audit):** >15 devs, >500K DAU, strict SLA, or a formal audit or contract (HIPAA, PCI, SOC2).
- **Sensitive data** (health, money, children, ID numbers) without a formal audit: at least Tier 2 (`--sensitive-data`).

## Step 2.4 — Preliminary Unit Economics & Margin Check
- Compute estimated **infra cost per 1,000 MAU** at **1× (Launch)**, **10×**,
  and **100×** (including AI token costs if AI Mode is active).
- Flag early if free-tier users, media egress, or LLM tokens threaten gross
  margin (require quotas, caching, or zero-egress storage right away).

## Step 2.5 — Write It in the Record
- `server`: where it runs, vCPU, memory, disk, operating system. **Always give a
  concrete machine size**, for the live and the test server, even if the user did
  not ask. If they own a server, say whether it is big enough and give the exact
  virtual machine to create on it.
- `cost`: low and high per month, one-time cost, currency the user thinks in,
  date, and what it assumes. Own server: rent is 0, but list what it still costs
  (UPS, outside backup, internet, domain, messages). Use prices from
  `lookup_kb.py` or a fetched price page; label anything else an estimate.
- **Price first, budget second.** Find a real machine of the size you need, write its
  price in `server.price_from`, then compare with the budget. Never lower a price to
  fit. When it is above the budget, say it in the first lines of STOP 2 and offer a
  smaller plan. Provider not known yet (tender, GeM): use the nearest one, for example
  "DigitalOcean 4 vCPU / 8 GB, USD 48, read 2027-01-01; government cloud can cost more".
- **Small costs too:** domain, messages, tax, and the exchange rate used.
- `project.tier`.

## Exit Deliverable (written in step 3, Tier 2 and 3)
- Draft `02-CAPACITY-MODEL.md` using [../templates/02-capacity-model.md](../templates/02-capacity-model.md).
- Mark all cost/traffic figures with assumptions, date, and `[Assumed]` status.
