# Stage 8: Platform, Delivery, Release Safety, Day-0 DX & FinOps

**Goal:** Pick the right-sized hosting/compute tier, establish client-owned
accounts and zero-downtime releases coupled to DB migrations, guarantee Day-0
local developer setup, and validate range-based FinOps + unit economics.

**Load:** [../references/hosting-oss-scorecard.md](../references/hosting-oss-scorecard.md).

> **The plan is already approved.** Work out the details of the technology, server
> and screens in `project.json`; do not choose again. If something must change,
> follow "When a new fact arrives" in [gates-and-changes](../protocol/gates-and-changes.md).
>
> **Small project (Tier 1):** write only "Server and start" and "Cost" in `08-SECURITY-AND-OPERATIONS.md`
> ([design](../templates/small-design.md), [security and operations](../templates/small-security-and-operations.md)).
> Needed: the approved server, exact start and update commands, real costs. Skip: staging clusters, canary releases, 3-year cost models.
> The "Exit Deliverable" files below are for Tier 2 and 3.

---

## Step 8.1 — Compute & Hosting Selection (3-Tier + OSS Scorecard)
**First: what does the user already own?** If they have a server, plan for it: the
virtual machine to create, operating system, how people reach it (local network,
fixed address, or a tunnel), https on that network, UPS, second internet line,
backup to a different place, and who can enter the room. Use
`lookup_kb.py --domain ownserver`. Recommend moving only with a concrete reason.

Otherwise compare **Open-Source Self-Hosted** (VPS + Docker/Coolify/Kamal), **Managed
Open-Source / Hybrid** (Fly.io, Managed Postgres, etc.), and **Paid Cloud/PaaS**
(Railway/Render/Vercel, AWS ECS/Cloud Run) using the **OSS Health & Exit
Scorecard** (license, CVE response, bus factor, HA/upgrade staffing cost, exit path).

## Step 8.2 — Client Ownership & Environment Parity (Non-Negotiable)
- **Client Org Ownership:** Cloud accounts, domains, DNS, email, Git org, secret
  manager, and Terraform/OpenTofu state bucket MUST belong to the **client**.
- **Zero Agent Prod Creds:** AI coding agents NEVER touch production secrets or
  run manual prod deploys. Production deploys run exclusively via CI/CD OIDC.
- **Environments:** Local (`docker compose up` + seed script + `.env.example`) →
  Staging (prod-like config, anonymized data, separate DB/keys) → Production.
- **Day-0 Developer Experience:** Verify a brand-new developer (or client) can
  clone the repo, copy `.env.example`, run one command (`make dev` / `docker compose up`),
  and hit working seeded APIs in < 5 minutes.

## Step 8.3 — CI/CD, Release ↔ Migration Coupling & Feature Flags
- **Pipeline Gates:** Lint/typecheck → Unit + Integration (real DB container) →
  Security/Secret/License scan → Build immutable tagged artifact → Deploy staging
  → Smoke test → Promote to prod.
- **Deploy ↔ Migration Order (Prevents Classic Outages):**
  1. Run backward-compatible **Expand** migration (N-1 app compatible).
  2. Deploy new app version (Rolling / Blue–Green / Canary) with health checks.
  3. Verify error rate & latency; run throttled backfill if needed.
  4. Only in a *later* release, run **Contract** migration after rollback window closes.
- **Rollback vs. Forward-Fix Tree:** Define instant app rollback (<5 min) vs.
  when schema state requires forward-fix; assign every **feature flag** an owner,
  kill-switch behavior, and max expiry date (≤ 90 days).

## Step 8.4 — Assurance & Testing Matrix (Proof, Not Just Intent)
Specify concrete verification tests by Tier:
- **Tier 1+:** Static/types, unit, real-DB integration, cross-tenant security
  test, E2E critical-path smoke, basic 2× peak load test.
- **Tier 2+:** Soak test (memory/connection leaks), autoscaling-lag test,
  dependency-down failure test, staged rollback rehearsal.
- **Tier 3:** Multi-AZ/region failover chaos test, external pentest.

## Step 8.5 — Range-Based FinOps Validation & Spend Guardrails
- Produce an itemized **Low / Expected / High monthly cost range** with **region,
  pricing date, and source/assumptions**—explicitly including: compute, DB,
  cache, storage, **egress/NAT/cross-AZ**, **non-prod/staging**, **backups/DR**,
  **observability log ingestion**, SaaS/AI tokens, and support minimums.
- Compute **3-Year TCO** and **10× / 100× unit cost per 1,000 MAU**.
- Rank top 3 **cost-sensitivity drivers** and configure **hard provider quotas,
  billing anomaly alerts (50% / 80% / 100% budget), and emergency kill switches**.

## Exit Deliverable
- Draft `09-DELIVERY-AND-COST.md` using [../templates/09-delivery-and-cost.md](../templates/09-delivery-and-cost.md)
  + update `04-adr-and-ledger.md`.
