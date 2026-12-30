# Principal Architect (`principal-architect`)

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
git clone https://github.com/rugvedjalit/principal-architect.git ~/.agents/skills/principal-architect
~/.agents/skills/principal-architect/install.sh --global
```
`install.sh --global` symlinks the single canonical directory (`~/.agents/skills/principal-architect`) into Antigravity (`~/.gemini/config/skills/`), Claude Code (`~/.claude/skills/`), OpenCode (`~/.config/opencode/skills/`), and any installed Codex/Cursor/Windsurf folders.

### Per-Project Repository
```bash
~/.agents/skills/principal-architect/install.sh --project /path/to/your-repo
```

---

## Tech Coverage: Types, Models & Examples

The skill keeps **all pure types & models** internally and surfaces only what matches your project's genuine requirements—always comparing **Open-Source (Self-Hosted)**, **Managed Open-Source**, and **Paid / Cloud SaaS** options directly from its local [`kb/`](./kb/) (0 web-search tokens):

| Tech Category | Types & Models Covered | 3 Examples *(OSS · Managed · Paid)* | Deep Catalog |
|---|---|---|---|
| **Relational & Distributed SQL** | RDBMS, ORDBMS, Embedded SQL, Compute–Storage Disaggregated, Distributed SQL (NewSQL) | 1. **PostgreSQL** *(OSS)* · 2. **Neon / Supabase** *(Managed-OSS)* · 3. **CockroachDB / Cloud Spanner** *(Paid)* | [`kb/databases.md`](./kb/databases.md) |
| **Document, KV & Wide-Column DBs** | Document-Oriented, Key-Value, Wide-Column (Column-Family), Distributed NoSQL, Local-First Sync | 1. **FerretDB / Apache Cassandra** *(OSS)* · 2. **MongoDB Atlas / ScyllaDB** *(Managed)* · 3. **AWS DynamoDB / Firestore** *(Paid)* | [`kb/databases.md`](./kb/databases.md) |
| **Specialized & Analytical DBs** | Inverted-Index Search, Vector (ANN), Columnar (OLAP), Time-Series, Property Graph, Spatial, Event Store, Cryptographic Ledger, RDF, Array/Tensor, XML, Hierarchical, Network, OODBMS, Deductive | 1. **Meilisearch / OpenSearch** *(Search)* · 2. **`pgvector` / Qdrant** *(Vector)* · 3. **ClickHouse / DuckDB / TimescaleDB** *(OLAP & TSDB)* | [`references/databases-and-storage.md`](./references/databases-and-storage.md) |
| **Object & Blob Storage** | Flat-Bucket Object Store, S3-Compatible Self-Hosted, Open-Table (Parquet/Iceberg), Hot/Warm/Cold Archival | 1. **SeaweedFS / Garage** *(OSS)* · 2. **Backblaze B2 / DO Spaces** *(Managed)* · 3. **Cloudflare R2 / AWS S3** *(Paid)* | [`kb/databases.md`](./kb/databases.md) |
| **Caching & Edge Delivery** | In-Memory KV, Local In-Process LRU, Distributed Data Grid, HTTP Reverse Proxy Cache, CDN / Edge, DB Materialized Views, Semantic AI Cache *(Cache-Aside, Write-Through/Behind, SWR)* | 1. **Valkey / Garnet / Memcached** *(KV)* · 2. **Caffeine / Hazelcast / Varnish** *(Local/Grid/Proxy)* · 3. **Cloudflare CDN / ElastiCache / Bunny.net** *(Edge/Cloud)* | [`kb/caching-and-cdn.md`](./kb/caching-and-cdn.md) |
| **Architecture & Client Delivery** | Modular Monolith, Monolith+Workers, Serverless, SOA/Microservices, EDA, CQRS, Event Sourcing, Plugin, Pipeline, Local-First, P2P, Multi-Tenant *(Vertical Slice, Hexagonal, DDD, BFF; SSR, SSG/ISR, SPA, PWA, Mobile)* | 1. **Modular Monolith + Vertical Slice** *(Default)* · 2. **Monolith + Async Workers** *(Background jobs)* · 3. **Shared DB + RLS Multi-Tenant + SSR/CDN** *(B2B SaaS)* | [`references/architecture-and-client.md`](./references/architecture-and-client.md) |
| **Communication, Queues & Transfer** | Sync *(REST, tRPC, GraphQL, gRPC, SOAP)* · Real-Time *(Polling, SSE, WebSockets, WebRTC, MQTT)* · Async *(Job Queues, Pub/Sub, Event Streams, Webhooks, Cron, Durable Workflows/Sagas, Outbox/CDC)* · Presigned Uploads & Email Relays | 1. **pg-boss / BullMQ / RabbitMQ** *(Queues)* · 2. **NATS JetStream / Kafka / Temporal** *(Streams & Sagas)* · 3. **AWS SQS / Centrifugo / Resend** *(Managed & RT/Email)* | [`kb/queues-streaming-comms.md`](./kb/queues-streaming-comms.md) |
| **Load Balancers, Scaling & Network** | Reverse Proxy, L7 ALB, L4 NLB, API Gateway, DB Pooler/Proxy, GSLB/Geo-DNS, Anycast *(RR, Least-Conn, P2C, EWMA, Consistent Hash; AKF X/Y/Z & Reactive/Predictive Scaling; VPC/PrivateLink/TLS/IPAM)* | 1. **Caddy / HAProxy / Envoy** *(L4/L7 LB)* · 2. **PgBouncer / PgCat / Supavisor** *(DB Pooler)* · 3. **AWS ALB / Cloudflare LB / WireGuard** *(Cloud & VPN)* | [`kb/load-balancers-networking.md`](./kb/load-balancers-networking.md) |
| **Compute, Hosting, IaC & CI/CD** | Self-Hosted PaaS, VPS/Bare Metal, Managed PaaS, Serverless FaaS/Containers, Managed K8s · Declarative/Code IaC · OIDC CI/CD · Rolling/Blue–Green/Canary Rollout | 1. **Coolify / Dokploy / Kamal** *(Self-Hosted PaaS)* · 2. **Google Cloud Run / Fly.io** *(Managed Containers)* · 3. **OpenTofu / Pulumi / GitHub Actions** *(IaC & CI/CD)* | [`kb/hosting-compute-cicd.md`](./kb/hosting-compute-cicd.md) |
| **Security, Auth, Billing & Legal** | Session Cookies, OIDC/PKCE, API Keys, SSO/MFA, Workload OIDC/mTLS · RBAC, RLS, ABAC, ReBAC · KMS/Secrets · STRIDE, PCI Offload, OSS License Gate, GDPR/DSAR | 1. **Better Auth / Keycloak / Authentik** *(OSS Auth)* · 2. **OpenBao / Infisical / OpenFGA** *(Secrets & ReBAC)* · 3. **Stripe / Paddle / Clerk** *(Billing & Auth SaaS)* | [`kb/security-auth-payments-obs-ai.md`](./kb/security-auth-payments-obs-ai.md) |
| **Observability, Overload & DR** | Structured Logs, RED/USE Metrics, Tracing, Error Tracking, Synthetic Uptime · Timeouts/Retry-Caps/Circuit-Breakers/Load-Shedding · Backup/Restore, Pilot Light, Warm Standby, Active-Active DR | 1. **OpenTelemetry / SigNoz** *(Unified OTel)* · 2. **Grafana + Prometheus + Loki** *(OSS Stack)* · 3. **Sentry / Uptime Kuma / Better Stack** *(Errors & Uptime)* | [`kb/security-auth-payments-obs-ai.md`](./kb/security-auth-payments-obs-ai.md) |
| **AI / LLM & Modernization Modes** | Direct Inference, RAG *(Pre-Retrieval ACLs)*, Tool/Agent Loops, Batch AI, Self-Hosted GPU Serving · Brownfield *(Strangler Fig, Branch-by-Abstraction, Dual-Write Cutover)* | 1. **LiteLLM / Langfuse / Promptfoo** *(Proxy, Tracing, Evals)* · 2. **vLLM / Ollama / OpenRouter** *(Serving & Routing)* · 3. **OpenAI / Anthropic / Gemini** *(Frontier APIs)* | [`modes/ai-llm.md`](./modes/ai-llm.md) |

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
principal-architect/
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
