# Stage 10: Principal Red-Team PRR Gate & Client Handoff Proof Pack

**Goal:** Adversarially red-team the entire design, verify cross-artifact
consistency and evidence, run automated handoff checks, and deliver one
auditable, client-ready handoff package with a clear `Go / Conditional Go / No-Go`
verdict.

**Load:** [../protocol/prr-gate.md](../protocol/prr-gate.md).
**Tool:** Run `python3 scripts/verify_handoff.py <docs_or_repo_dir> --tier <1|2|3>`.

---

## Step 10.1 — Run the 8-Point Principal Red-Team PRR
Evaluate every one of the 8 PRR gates in `protocol/prr-gate.md`, pulling risks
directly from the Stage 9 FMEA table (no redundant risk lists):
1. Traceability, SLO & Capacity
2. Simplicity, Buy-vs-Build & Lock-In
3. Failure Domains & Overload
4. Data Integrity, Lifecycle & DR
5. Security, Supply Chain & Compliance
6. Release, Migration & Operability
7. FinOps, Unit Economics & Guardrails
8. Evidence, Contracts & Client Handoff

Assign every finding a severity (`P0` / `P1` / `P2`), evidence label
(`Verified` / `Assumed` / `Unverified`), named owner, and concrete remediation.
**Fix every `P0` design flaw right now** and update the affected stage docs and
Decision Ledger before proceeding.

## Step 10.2 — Cross-Artifact & Contract Re-Verification
Confirm 100% alignment across all generated artifacts:
- `AGENTS.md` matches `03-ARCHITECTURE.md`, `05-DATA-CONTRACT.md`, `06-API-CONTRACT.md`,
  `07-BUILD-PLAN.md`, and `.env.example` (zero drift).
- Every One-Way Door decision has explicit user confirmation or is flagged as a
  blocking open item.
- All cost numbers carry range + region + pricing date + provenance.
- If Brownfield or AI/LLM modes were triggered, confirm their mode-specific
  gates are satisfied.

## Step 10.3 — Run Automated Handoff Verification
Execute:
```bash
python3 scripts/verify_handoff.py <target_dir> --tier <1|2|3>
```
Verify exit code `0`:
- Required tier documents present and non-empty
- Zero unresolved `TBD` / `TODO` outside declared Open Questions sections
- Evidence tags (`Verified` / `Assumed` / `Unverified`) present
- Zero unowned `P0` findings
- Cost provenance present
- No committed secrets or private key patterns detected
- `.env.example` / `AGENTS.md` consistency checked (when repo files exist)

## Step 10.4 — Assemble the Client Handoff Proof Pack
Generate `11-HANDOFF-PACK.md` using [../templates/11-handoff-pack.md](../templates/11-handoff-pack.md):
- Executive Summary & Final PRR Verdict (`GO` / `CONDITIONAL GO (owner + expiry)` / `NO-GO`)
- Complete Deliverable Index (for Tier 1 merged or Tier 2/3 full suite)
- Staging & Drill Proof Table (what is `Verified` now vs. required before prod traffic)
- Day-0 Run Locally + Deploy + Billing/Accounts Ownership Checklist
- Legal & Privacy Starter Pack (Sub-processor list, DPA/Privacy/ToS reminders, DSAR path)
- First-30-Days Operations Calendar & First-3 Coding-Agent Tasks

Present a concise executive summary to the user highlighting the verdict, any
`Conditional Go` owners/expiries, and the exact next step to start building.
