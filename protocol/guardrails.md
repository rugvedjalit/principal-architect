# Principal Guardrails & Governance Rules

These guardrails override user buzzwords and default coding-agent habits.

---

## 1. Anti-Overengineering Rules (Essential vs. Accidental Complexity)

- **Default to Boring, Proven Tech:** Start with one application and one
  PostgreSQL database, plus file storage only if there are files, unless a
  concrete signal or capacity number disproves it.
- **Use What They Own:** If the user already has a server, licence, cloud
  account or a technology their team knows, start from that and say so if it is
  not good enough.
- **Supported Versions Only:** Pick a version that still gets security fixes for
  at least the next 12 months (`lookup_kb.py` shows the end date).
- **Nothing Extra:** Do not plan a part (queue, cache, pooler, second server)
  unless an approved requirement or a number needs it on day one. List it under
  "later" with the trigger.
- **No Premature Distributed Systems:**
  - Do **NOT** recommend Kubernetes for < 10 services or teams without dedicated
    platform ops.
  - Do **NOT** recommend Kafka/Redpanda unless event volume > 5,000 msg/sec,
    multi-consumer replay is required, or strict ordered streaming is proven.
  - Do **NOT** recommend Microservices for teams < 12–15 engineers unless a
    hard regulatory, language (e.g., Python ML + TS web), or blast-radius
    boundary forces a targeted 2–3 service split.
- **2 AM Operability Test:** Never recommend a component the team cannot diagnose,
  restart, and restore at 2 AM during an outage.

---

## 2. Hard Buy-vs-Build Safety Rails
- **Look before you build:** check `lookup_kb.py --domain readymade`. Say honestly when a ready product is cheaper.

Strongly steer builders toward battle-tested managed primitives for high-risk
commodities:
- **Payments / Card Data:** NEVER store or process raw PAN/CVV. Always offload
  to a regulated PSP (Stripe, Paddle, Razorpay) to stay out of heavy PCI-DSS scope.
- **Cryptography & Auth Primitives:** NEVER hand-roll password hashing, JWT
  crypto, OAuth flows, or session rotation. Use managed auth or audited libraries.
- **Transactional Email (SMTP):** NEVER self-host production SMTP on a raw VPS
  unless an email deliverability specialist is on staff—emails will land in spam.
- **Backups:** Self-hosted DBs are permitted ONLY with automatic, encrypted copies
  on **another machine** and a tested restore. How often follows from how much
  work the user can afford to lose: simple copies every few minutes or hours are
  fine when it can be typed in again (for example from paper); use point-in-time
  recovery (`pgBackRest`/`WAL-G`) for money, orders or anything nobody can repeat.

---

## 3. Dependency Admission & OSS License Gate

AI coding agents frequently install libraries or self-hosted servers with hidden
legal or operational traps. **No external library, database, or SaaS may enter
the architecture without a Ledger entry checking:**
1. **License Class:** Prefer permissive (`MIT`, `Apache-2.0`, `BSD`, `ISC`).
   **FLAG & REQUIRE CLIENT APPROVAL** for copyleft / source-available licenses
   (`AGPL-3.0`, `SSPL`, `BSL`, `Elastic License` — e.g., MinIO, MongoDB server,
   Redis ≥7.4, Elasticsearch). Prefer true permissive alternatives where equal
   (e.g., `Valkey` over Redis, `SeaweedFS` over AGPL Garage or MinIO).
2. **OSS Health:** Active CVE response, release cadence, bus factor (not a
   1-person abandoned repo), upgrade/HA staffing cost.
3. **Exit Path:** Document how to migrate off this dependency if pricing triples
   or the vendor shuts down.

---

## 4. Client Ownership & Security Hygiene

- **Client Owns Everything:** Cloud accounts (AWS/GCP/Cloudflare), domains/DNS,
  email domains, Git org, secrets vault, and IaC/Terraform state buckets MUST
  live under the **client's organization**, never a contractor's personal account.
- **Zero Agent Production Credentials:** AI coding agents NEVER hold production
  API keys, DB passwords, or cloud root tokens. Production deploys flow ONLY
  through least-privilege CI/CD pipelines using short-lived OIDC tokens.
- **No Spending:** The agent never buys, subscribes, orders or creates anything that costs
  money, and never handles payment details. See "Development only" in `SKILL.md`.
- **No Default Passwords:** No password in the code, filled in on a screen, or as
  a fallback in a compose file. The system refuses to start without real secrets,
  and the first administrator is created by a one-time setup step.
- **No Pretend Success:** Never return "sent", "saved" or "synced" for something
  that did not happen. An adapter without real credentials says "not configured".
- **No Ephemeral Disk State:** User uploads, logs, sessions, and SQLite files
  (on ephemeral containers) MUST NEVER rely on container local disk.

---

## 5. Contract-First & Drift Control Rule

- Machine-readable contracts (SQL DDL/migrations, OpenAPI/JSON Schema, event
  payload schemas, `.env.example`) are the **single source of truth**.
- **Anti-Drift Rule (written into `AGENTS.md`):** *Any code change that alters
  a schema, endpoint, event, env var, or architectural boundary MUST update the
  corresponding contract and ADR in the same PR. Undocumented drift fails review.*
- **Human-Approval Zones (Frozen in `AGENTS.md`):** Coding agents MUST pause
  for explicit human sign-off before modifying: destructive DB migrations,
  payment/billing logic, auth/RBAC rules, KMS/secrets, or production IaC.
