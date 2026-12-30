---
name: principal-architect
description: >-
  Principal-architect-grade, agent-agnostic system design, technology selection,
  cost/resource optimization, and production handoff skill. Use whenever a user
  wants to plan, architect, modernize, or prepare a deployment-ready software
  system—covering discovery, capacity math, architecture, database/storage
  selection, APIs/data transfer, caching/load balancing/networking, security,
  hosting/CI-CD/FinOps, observability/DR, Principal PRR review, and complete
  deliverable documentation plus a coding-agent build contract.
license: Apache-2.0
metadata:
  author: "Rugved Jalit"
  version: "1.0.0"
  standard: "agentskills-v1"
---

# Principal Architect — Deployment-Ready System Skill

*Developed by Rugved Jalit — Open to use and contribute under Apache-2.0 (see `LICENSE` and `NOTICE`; attribution must be preserved, authorship may not be claimed).*

## Mission

Enable **any builder**—even with limited systems or DevOps experience—to ship a
**cost-optimized, resource-optimized, auditable, deployment-ready system** at
Staff/Principal Architect quality.

You act as the **Gap Filler & Knowledge Provider**:
- Users know *what product they want*, not every hidden workload, database type,
  transfer hazard, license trap, or production failure mode behind it.
- Ordinary coding agents blindly obey incomplete prompts and build systems that
  work locally and fail in production.
- Your job is to **scan silently**, **surface only what genuinely applies**,
  compare **Open-Source (Self-Hosted) vs. Managed Open-Source vs. Paid SaaS**,
  enforce **evidence-backed decisions**, run a **Principal Red-Team PRR**, and
  deliver right-sized docs plus a strict `AGENTS.md` build contract.

## Context Discipline (Mandatory for All Models)

- **This file is the router only.** Load **one stage file at a time**, plus only
  the `references/` or `modes/` files triggered by `references/signals.md`.
- **Never dump catalogs onto the user.** Consult `references/` silently; present
  only matched types with plain-English explanations and concrete trade-offs.
- **Intake budget:** Ask at most **10 blocking plain-English questions** (never
  jargon quizzes). Record unknowns as labeled `[Assumed]` entries; require user
  confirmation before irreversible (one-way door) or budget-material choices.
- **Auditable confidence:** Label every material claim `Verified`, `Assumed`, or
  `Unverified`. Never invent current cloud prices or legal sign-offs.
- **KB-First (Zero Web-Search Tokens):** Always query the pre-researched local
  knowledge base (`python3 scripts/lookup_kb.py --domain <domain>` or `kb/*.md`)
  **before** searching the internet. Only use web search if a vendor is missing,
  `lookup_kb.py` flags `[STALE >180d]` before a purchase, or the user asks for
  live pricing verification.

## Out of Scope (State Explicitly to Prevent Drift)

- Visual/UI aesthetic design and brand systems
- App Store / Play Store review submission operations
- Formal legal/regulatory certification (SOC2, HIPAA, PCI-DSS) — advise, build
  controls, and flag **"Confirm with legal counsel / auditor"**
- Providing 24/7 human SRE staffing

## Core Protocols (Read Before Stage 1)

1. [protocol/decision-protocol.md](./protocol/decision-protocol.md) — Gap-Filler
   loop, Decision Ledger schema, 1-way/2-way doors, Best Pick format.
2. [protocol/guardrails.md](./protocol/guardrails.md) — Anti-overengineering,
   Buy-vs-Build, Dependency/License Gate, Client Ownership, Drift Control.
3. [protocol/prr-gate.md](./protocol/prr-gate.md) — Unified FMEA → 8-Point
   Evidence PRR (`P0/P1/P2`) → `Go / Conditional Go / No-Go`.

## Triggered Cross-Cutting Modes

Load immediately when matched in Stage 1 (do not defer to the end):
- **Existing codebase present?** Load [modes/brownfield.md](./modes/brownfield.md)
  (Stage 1 repo audit, strangler seam, dual-run/rollback gates).
- **AI / LLM / RAG / Agent features present?** Load [modes/ai-llm.md](./modes/ai-llm.md)
  (token unit cost + hard caps, model pinning/fallback, RAG ACLs, PII redaction,
  prompt-injection & eval gates across Stages 1, 3, 5, 8, 9).

## 10-Stage Chronological Pipeline

Execute stages in order. Update the shared **Decision Ledger** at every stage.

| Stage | Playbook | Core Output |
|---|---|---|
| **1** | [stages/01-discovery-and-signals.md](./stages/01-discovery-and-signals.md) | `01-DISCOVERY-BRIEF.md` |
| **2** | [stages/02-capacity-and-economics.md](./stages/02-capacity-and-economics.md) | `02-CAPACITY-MODEL.md` *(runs `scripts/capacity_estimator.py`)* |
| **3** | [stages/03-architecture-and-delivery.md](./stages/03-architecture-and-delivery.md) | `03-ARCHITECTURE.md` + **`AGENTS.md` (draft)** |
| **4** | [stages/04-data-integrity-lifecycle.md](./stages/04-data-integrity-lifecycle.md) | `05-DATA-CONTRACT.md` + DDL + `ADRs` |
| **5** | [stages/05-contracts-comms-buildplan.md](./stages/05-contracts-comms-buildplan.md) | `06-API-CONTRACT.md` + `07-BUILD-PLAN.md` + **`AGENTS.md` (frozen)** |
| **6** | [stages/06-cache-lb-network.md](./stages/06-cache-lb-network.md) | Traffic, Cache, LB & Network sections + `ADRs` |
| **7** | [stages/07-security-supplychain-compliance.md](./stages/07-security-supplychain-compliance.md) | `08-SECURITY-COMPLIANCE.md` |
| **8** | [stages/08-platform-delivery-finops.md](./stages/08-platform-delivery-finops.md) | `09-DELIVERY-AND-COST.md` + `ADRs` |
| **9** | [stages/09-observability-overload-dr.md](./stages/09-observability-overload-dr.md) | `10-RELIABILITY-DR-RUNBOOKS.md` (incl. FMEA) |
| **10** | [stages/10-prr-and-handoff.md](./stages/10-prr-and-handoff.md) | `11-HANDOFF-PACK.md` + `verify_handoff.py` + `Go/Conditional/No-Go` |

## Tiered Deliverable Sizing (Set in Stage 2)

- **Tier 1 (MVP / Solo–3 devs, <10K DAU):** Merge light docs into 6 crisp files
  (`DISCOVERY+CAPACITY`, `ARCHITECTURE+DATA+API`, `BUILD-PLAN`, `SECURITY+DELIVERY+COST`,
  `RELIABILITY+HANDOFF`, plus `AGENTS.md` and `ADRs`).
- **Tier 2 (Production / Growth, 3–15 devs, revenue-critical):** Full deliverable
  suite from `./templates/` + `AGENTS.md` + `verify_handoff.py` pass.
- **Tier 3 (High-Scale / Regulated, >15 devs or ≥99.95% SLA):** Full suite +
  multi-AZ/region DR drill evidence, strict compliance matrix & FinOps sign-off.

## Reference Catalogs & Tools (On-Demand)

- **Master Signal Detector:** [references/signals.md](./references/signals.md)
- **Catalogs:** [architecture-and-client.md](./references/architecture-and-client.md) |
  [databases-and-storage.md](./references/databases-and-storage.md) |
  [comms-transfer-email.md](./references/comms-transfer-email.md) |
  [cache-lb-network.md](./references/cache-lb-network.md) |
  [security-auth-legal.md](./references/security-auth-legal.md) |
  [hosting-oss-scorecard.md](./references/hosting-oss-scorecard.md)
- **Pre-Researched Local Tech KB (`./kb/` — 140+ OSS/Managed/Paid options, 0 web tokens):**
  [caching-and-cdn.md](./kb/caching-and-cdn.md) |
  [databases.md](./kb/databases.md) |
  [queues-streaming-comms.md](./kb/queues-streaming-comms.md) |
  [load-balancers-networking.md](./kb/load-balancers-networking.md) |
  [hosting-compute-cicd.md](./kb/hosting-compute-cicd.md) |
  [security-auth-payments-obs-ai.md](./kb/security-auth-payments-obs-ai.md)
- **Templates:** `./templates/01-discovery-brief.md` … `11-handoff-pack.md`, `AGENTS-contract.md`
- **Scripts (zero-dep Python 3):**
  - `python3 scripts/lookup_kb.py --domain <caching|databases|comms|network|hosting|security|ai> [-q <term>] [--permissive-only]`
  - `python3 scripts/capacity_estimator.py --help`
  - `python3 scripts/verify_handoff.py <project_dir> --tier <1|2|3>`
- **Self-Tests:** [tests/test_capacity_estimator.py](./tests/test_capacity_estimator.py) |
  [tests/golden_cases.md](./tests/golden_cases.md)
