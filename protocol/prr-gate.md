# Unified Risk Chain: FMEA → Principal Red-Team PRR → Launch Gate

Do **not** create three separate redundant checklists. Use **one unified risk
chain**: Stage 9 builds the **FMEA table**, which feeds the **8-Point Principal
Red-Team PRR** in Stage 10, which produces the final **Go / Conditional Go /
No-Go** verdict.

---

## 1. Severity Definitions

| Severity | Meaning | Launch Effect |
|---|---|---|
| **P0 (Blocker)** | Data loss, security/tenant breach, unrecoverable outage, runaway uncapped cost, missing rollback on destructive migration, or missing client ownership. | **Blocks `Go`.** Must be fixed and verified before launch. |
| **P1 (Major)** | Degraded resilience, missing drill evidence, unverified scaling trigger, or temporary manual ops step with acceptable workaround. | Allows **`Conditional Go`** ONLY with named owner + hard expiry date (≤ 30 days). |
| **P2 (Advisory)** | Future optimization, Tier 2/3 hardening deferred cleanly to a documented scaling trigger. | Logged in backlog; does not block launch. |

---

## 2. The 8-Point Principal Red-Team PRR Gate

Attack your own architecture adversarially across all 8 gates. Every gate must
cite concrete evidence (`Verified` / `Assumed` / `Unverified`).

| # | PRR Gate | Adversarial Questions to Attack | Typical P0 Blocker |
|---|---|---|---|
| **1** | **Traceability, SLO & Capacity** | Does every tech choice trace to a Stage 1–2 requirement/number? Are burst (5×–10×) bottlenecks identified? | Unbounded endpoints, missing capacity math, or unjustified complex stack |
| **2** | **Simplicity, Buy-vs-Build & Lock-In** | Can a non-expert operate this at 2 AM? Are AGPL/SSPL traps flagged? Is exit path documented for 1-way doors? | Unapproved AGPL/SSPL dep, hand-rolled auth/payments, or premature K8s/Kafka |
| **3** | **Failure Domains & Overload** | What happens at 2× peak or when DB, cache, or a 3rd-party API hangs? Are timeout, retry-storm cap, circuit breaker & load shedding defined? | Missing timeouts/retries cap, cache-down crashes app, or single point of failure violating SLA |
| **4** | **Data Integrity, Lifecycle & DR** | Can concurrent requests double-charge or oversell? Are backups isolated/immutable with KMS recovery & tested restore? | Race condition on money/inventory, untested backups, or no retention/DSAR plan |
| **5** | **Security, Supply Chain & Compliance** | Are DB ports private? CI using OIDC (no static cloud keys)? Tenant isolation/BOLA/SSRF tested? Compliance gaps flagged for counsel? | Public DB (`0.0.0.0/0`), committed secrets, missing webhook HMAC, or agent holding prod creds |
| **6** | **Release, Migration & Operability** | Are migrations expand/contract + N-1 compatible? Is rollback rehearsed? Does `docker compose up` work Day-0? Are top-5 runbooks linked to alerts? | Destructive migration breaking app rollback, broken local setup, or alert with no runbook |
| **7** | **FinOps, Unit Economics & Guardrails** | Are costs range-based with date/region + non-prod/DR/egress/NAT/logs? Are 10× unit economics viable? Are hard spend caps + anomaly alerts set? | Uncapped LLM/egress runaway with no quota or billing alert |
| **8** | **Evidence, Contracts & Client Handoff** | Does `verify_handoff.py` pass? Are OpenAPI/DDL/`AGENTS.md`/`BUILD-PLAN.md` consistent? Are all accounts in client's org? | Unresolved `TBD` outside open-questions, missing `P0` owners, or builder-owned prod accounts |

---

## 3. Verdict Rules

- **`GO`:** Zero open `P0` findings; all launch-critical evidence labeled
  `Verified`; `verify_handoff.py` exits `0`.
- **`CONDITIONAL GO`:** Zero open `P0` findings; open `P1` items each have a
  named human owner, mitigation, and expiry date (max 30 days).
- **`NO-GO`:** Any unresolved `P0` finding, failed contract/secret check, or
  unconfirmed One-Way Door assumption. List exact fixes required to re-run gate.
