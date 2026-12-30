# Deployment-Ready System Architect (`deployment-ready-system`)

**Developed by [Rugved Jalit](https://github.com/rugvedjalit)** · Licensed under **Apache-2.0** (see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE))

An **agent-agnostic, Principal-Architect-grade Agent Skill** (`agentskills-v1`) that helps any developer—even with limited systems or DevOps experience—design, cost-optimize, resource-optimize, document, and hand off a **complete, auditable, deployment-ready software system**.

Works seamlessly across **Antigravity / Gemini, Claude Code, OpenCode, OpenAI Codex, Cursor, GitHub Copilot, Windsurf, Cline**, and both frontier & local/open models (DeepSeek, Qwen, Gemma, Claude, Gemini, GPT).

---

## Why This Skill Exists (The Gap-Filler Engine)

- **Users** know *what product they want to build*, not every hidden database type, file-upload egress trap, race condition, AGPL/SSPL license hazard, or DR posture behind it.
- **Ordinary AI coding agents** blindly obey incomplete prompts and build systems that work locally and break in production.
- **This skill fills the gap:**
  1. **Master Signal Detector (`references/signals.md`)** uncovers hidden product, lifecycle, monetization, abuse, and AI workloads.
  2. **Pre-Researched Local Tech KB (`kb/` — 110+ verified tools)** gives Open-Source, Managed-OSS, and Paid options with **zero web-search tokens** via `scripts/lookup_kb.py`.
  3. **Chronological 10-Stage Product Pipeline (`stages/`)** turns plain-English requirements into range-based capacity math, architecture, data/API contracts, caching/LB/network, security/supply chain, FinOps, DR/FMEA, and an **8-Point Principal Red-Team PRR (`Go / Conditional Go / No-Go`)**.
  4. **Contract-First Handoff** creates a living `AGENTS.md` build contract at Stage 3, freezes it with a vertical-slice `BUILD-PLAN.md` at Stage 5, and verifies deliverables with `scripts/verify_handoff.py`.

---

## Quick Install

### Global (All Installed Agents — Single Source of Truth)
```bash
git clone https://github.com/rugvedjalit/deployment-ready-system.git ~/.agents/skills/deployment-ready-system
~/.agents/skills/deployment-ready-system/install.sh --global
```
`install.sh --global` symlinks the single canonical directory (`~/.agents/skills/deployment-ready-system`) into Antigravity (`~/.gemini/config/skills/`), Claude Code (`~/.claude/skills/`), OpenCode (`~/.config/opencode/skills/`), and any installed Codex/Cursor/Windsurf folders.

### Per-Project Repository
```bash
~/.agents/skills/deployment-ready-system/install.sh --project /path/to/your-repo
```

---

## 10-Stage Chronological Pipeline

| Stage | Focus | Key Output |
|---|---|---|
| **1** | Discovery, Scope & Master Signal Scan (+ Brownfield/AI mode triggers) | `01-DISCOVERY-BRIEF.md` |
| **2** | Workload Profiling, SLO/RPO/RTO, Capacity Math & Unit Economics | `02-CAPACITY-MODEL.md` |
| **3** | Architecture, Client Delivery & **`AGENTS.md` Birth** | `03-ARCHITECTURE.md` + `AGENTS.md` (draft) |
| **4** | Data, Databases (all 23+12 types), Multi-Tenancy, Integrity & Lifecycle | `05-DATA-CONTRACT.md` + DDL + `ADRs` |
| **5** | Contracts, Comms, Transfer, Email & **`BUILD-PLAN.md` + `AGENTS.md` Freeze** | `06-API-CONTRACT.md` + `07-BUILD-PLAN.md` |
| **6** | Caching, Edge, Load Balancing, Scaling & Network Lifecycle | Traffic/Cache/LB/Network specs |
| **7** | Security, Auth, Supply Chain (CI OIDC/SBOM), Licensing & Compliance | `08-SECURITY-COMPLIANCE.md` |
| **8** | Platform, Client Ownership, Release↔Migration Safety, Day-0 DX & FinOps | `09-DELIVERY-AND-COST.md` |
| **9** | Observability, Overload Policy, DR Posture, Unified FMEA & Runbooks | `10-RELIABILITY-DR-RUNBOOKS.md` |
| **10** | 8-Point Principal Red-Team PRR Gate & Client Proof Pack | `11-HANDOFF-PACK.md` (`Go`/`Conditional`/`No-Go`) |

---

## Built-In Zero-Dependency Python 3 CLIs

```bash
# 1. Query pre-researched local KB (0 web-search tokens; auto-warns if stale >180d)
python3 scripts/lookup_kb.py --domain caching --permissive-only
python3 scripts/lookup_kb.py --domain databases -q vector

# 2. Compute Low / Expected / Burst capacity ranges, Tier, bottleneck & 1x/10x/100x unit cost
python3 scripts/capacity_estimator.py --mau 25000 --media-mb-per-dau 5 --ai-calls-per-dau 4 --team-size 4

# 3. Verify generated project handoff docs, evidence labels, P0 owners, secrets & .env.example sync
python3 scripts/verify_handoff.py /path/to/project --tier 2

# 4. Run skill self-tests
python3 -m unittest discover -s tests -v
```

---

## Repository Structure

```text
deployment-ready-system/
├── SKILL.md           # Context-lean router (130 lines, agentskills-v1)
├── protocol/          # Decision Ledger, Guardrails, Unified FMEA → PRR Gate
├── stages/            # 10 chronological stage playbooks
├── modes/             # Triggered cross-cutting modes (AI/LLM, Brownfield)
├── references/        # Compact pure-type & Signal Detector catalogs
├── kb/                # 6 pre-researched OSS / Managed-OSS / Paid option tables (110+ tools)
├── templates/         # 11 client-ready deliverables + AGENTS.md contract
├── scripts/           # lookup_kb.py, capacity_estimator.py, verify_handoff.py
├── tests/             # Automated unit tests + 5 Golden Anti-Overengineering benchmark cases
├── install.sh         # Universal cross-agent symlink installer
├── LICENSE            # Apache-2.0
└── NOTICE             # Attribution & Non-Claim Notice (Rugved Jalit)
```

---

## Contributing & Attribution

Contributions (especially quarterly `kb/*.md` pricing/license refreshes, new golden cases, and validator improvements) are warmly welcome! See [`CONTRIBUTING.md`](./CONTRIBUTING.md).

- **Use freely:** You own 100% of the architecture docs and code you build for your own projects.
- **Preserve credit:** Per [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE), all copies and derivative works of this skill must retain attribution to **Rugved Jalit** and may not claim original authorship or endorsement.
