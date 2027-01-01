# Principal Architect (`principal-architect`)

> **You bring the idea. It brings the architect.**
>
> Anyone with an idea, even without technical knowledge, should be able to build the best complete system for their need, at the lowest sensible cost, guided step by step.

**Developed by [Rugved Jalit](https://github.com/rugvedjalit)** · Licensed under **Apache-2.0** (see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE))

An agent skill that takes anyone, including people who have never built software, from an idea to a system that is **planned, approved, built and proven**. It works with any agent that supports skills: Claude Code, OpenCode, Antigravity / Gemini, Codex, Cursor, Copilot, Windsurf, Cline.

## What you get

| Step | What happens | You decide |
|---|---|---|
| **1. Understand** | A few plain questions and a list: in the first version, later, not included | Yes or change it |
| **2. Plan** | One simple pack: who uses it, technology table with reasons, server size, cost, flowcharts, **clickable screens**, and what you must buy or register yourself | Yes or change it |
| **3. Build** | Detailed documents, then working slices of only what you approved | See each slice |
| **4. Prove** | It is started like a real launch and every request is tested and ticked off | Accept it or not |

The agent must stop and wait for you after steps 1, 2 and 4. Your words, answers and approvals are kept in `docs/project.json`, so another agent can continue later.

## Why it exists

- People know what they want, not the hidden work behind it: backups, double bookings, licences, message registration, the size of the server.
- Coding agents tend to build too much, too early, and then call it finished.
- This skill finds the hidden needs, offers open-source, managed and paid options from a local knowledge base, and only accepts "tested" when a test was really run.

- It knows the usual users, rules, ready-made products and mistakes of 10 fields, and has a method for every other one.

It does not promise that a system is perfect. It shows what was asked, what was tested and what was not.

## Fields it knows

| Field | Covers | Rules it reminds you of (India first) |
|---|---|---|
| [Healthcare](./industries/healthcare.md) | Clinics, hospitals, labs, camps | DPDP, EHR standards, telemedicine, ABDM, HIPAA |
| [Education](./industries/education.md) | Schools, coaching, online courses | Children's data, APAAR, coaching rules, FERPA |
| [Online shop](./industries/online-shop.md) | Shops, marketplaces, delivery | E-commerce rules, GST invoice, product details |
| [Restaurant and hotel](./industries/restaurant-hotel.md) | Billing, kitchen, rooms, bookings | FSSAI, GST, guest register |
| [Real estate and maps](./industries/real-estate.md) | Listings, plots, rent, construction | RERA, map and border rules |
| [Finance](./industries/finance.md) | Lending, payments, insurance, accounts | RBI, SEBI, IRDAI, PCI DSS |
| [HR and payroll](./industries/hr-payroll.md) | Attendance, leave, salary | Labour Codes, EPF, ESI, Income-tax Act 2025 |
| [Factory and stock](./industries/factory-stock.md) | Warehouse, machines, transport | E-invoice, e-way bill, traceability |
| [Government and NGO](./industries/government-ngo.md) | Applications, complaints, donations | GIGW, accessibility, FCRA |
| [Company website](./industries/company-website.md) | Sites, portfolios, blogs | Cookies, accessibility, company details |
| [Any other field](./industries/other.md) | A seven-step method | How to find the right rules |

**It never spends your money.** The skill is for development only: it does not buy, subscribe, open accounts or ask for payment details. Prices are information, and you decide what to buy. There are no paid parts, adverts or referral links in it. The only script that uses the internet is `refresh_kb.py`, which reads public pages for maintainers and sends nothing about you or your project.

This is guidance, not legal advice. Every rule shows its source and whether it was read on the official page.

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

The skill keeps **all pure types & models** internally and surfaces only what matches your project's genuine requirements—always comparing **Open-Source (Self-Hosted)**, **Managed Open-Source**, and **Paid / Cloud SaaS** options directly from its local [`kb/`](./kb/) (fewer web searches). Old tools are left out; [`kb/retired.json`](./kb/retired.json) says what to use instead. Each of the 1,089 rows also says **where** to use the tool, **when**, and **why**, with what it does better or worse than the others: [`kb/guide/`](./kb/guide/).

| Tech Category | Types & Models Covered | 3 Examples *(OSS · Managed · Paid)* | Deep Catalog |
|---|---|---|---|
| **Relational & Distributed SQL** | RDBMS, ORDBMS, Embedded SQL, Compute–Storage Disaggregated, Distributed SQL (NewSQL) | 1. **PostgreSQL** *(OSS)* · 2. **Neon / Supabase** *(Managed-OSS)* · 3. **CockroachDB / Cloud Spanner** *(Paid)* | [`kb/databases.md`](./kb/databases.md), more: [`kb/databases-more.md`](./kb/databases-more.md) |
| **Document, KV & Wide-Column DBs** | Document-Oriented, Key-Value, Wide-Column (Column-Family), Distributed NoSQL, Local-First Sync | 1. **FerretDB / Apache Cassandra** *(OSS)* · 2. **MongoDB Atlas / ScyllaDB** *(Managed)* · 3. **AWS DynamoDB / Firestore** *(Paid)* | [`kb/databases.md`](./kb/databases.md) |
| **Specialized & Analytical DBs** | Inverted-Index Search, Vector (ANN), Columnar (OLAP), Time-Series, Property Graph, Spatial, Event Store, Cryptographic Ledger, RDF, Array/Tensor, XML, Hierarchical, Network, OODBMS, Deductive | 1. **Meilisearch / OpenSearch** *(Search)* · 2. **`pgvector` / Qdrant** *(Vector)* · 3. **ClickHouse / DuckDB / TimescaleDB** *(OLAP & TSDB)* | [`references/databases-and-storage.md`](./references/databases-and-storage.md) |
| **Object & Blob Storage** | Flat-Bucket Object Store, S3-Compatible Self-Hosted, Open-Table (Parquet/Iceberg), Hot/Warm/Cold Archival | 1. **SeaweedFS / Garage** *(OSS)* · 2. **Backblaze B2 / DO Spaces** *(Managed)* · 3. **Cloudflare R2 / AWS S3** *(Paid)* | [`kb/databases.md`](./kb/databases.md) |
| **Caching & Edge Delivery** | In-Memory KV, Local In-Process LRU, Distributed Data Grid, HTTP Reverse Proxy Cache, CDN / Edge, DB Materialized Views, Semantic AI Cache *(Cache-Aside, Write-Through/Behind, SWR)* | 1. **Valkey / Garnet / Memcached** *(KV)* · 2. **Caffeine / Hazelcast / Varnish** *(Local/Grid/Proxy)* · 3. **Cloudflare CDN / ElastiCache / Bunny.net** *(Edge/Cloud)* | [`kb/caching-and-cdn.md`](./kb/caching-and-cdn.md) |
| **Architecture & Client Delivery** | Modular Monolith, Monolith+Workers, Serverless, SOA/Microservices, EDA, CQRS, Event Sourcing, Plugin, Pipeline, Local-First, P2P, Multi-Tenant *(Vertical Slice, Hexagonal, DDD, BFF; SSR, SSG/ISR, SPA, PWA, Mobile)* | 1. **Modular Monolith + Vertical Slice** *(Default)* · 2. **Monolith + Async Workers** *(Background jobs)* · 3. **Shared DB + RLS Multi-Tenant + SSR/CDN** *(B2B SaaS)* | [`references/architecture-and-client.md`](./references/architecture-and-client.md) |
| **Communication, Queues & Transfer** | Sync *(REST, tRPC, GraphQL, gRPC, SOAP)* · Real-Time *(Polling, SSE, WebSockets, WebRTC, MQTT)* · Async *(Job Queues, Pub/Sub, Event Streams, Webhooks, Cron, Durable Workflows/Sagas, Outbox/CDC)* · Presigned Uploads & Email Relays | 1. **pg-boss / BullMQ / RabbitMQ** *(Queues)* · 2. **NATS JetStream / Kafka / Temporal** *(Streams & Sagas)* · 3. **AWS SQS / Centrifugo / Resend** *(Managed & RT/Email)* | [`kb/queues-streaming-comms.md`](./kb/queues-streaming-comms.md), more: [`kb/messaging-more.md`](./kb/messaging-more.md) |
| **Load Balancers, Scaling & Network** | Reverse Proxy, L7 ALB, L4 NLB, API Gateway, DB Pooler/Proxy, GSLB/Geo-DNS, Anycast *(RR, Least-Conn, P2C, EWMA, Consistent Hash; AKF X/Y/Z & Reactive/Predictive Scaling; VPC/PrivateLink/TLS/IPAM)* | 1. **Caddy / HAProxy / Envoy** *(L4/L7 LB)* · 2. **PgBouncer / PgCat / Supavisor** *(DB Pooler)* · 3. **AWS ALB / Cloudflare LB / WireGuard** *(Cloud & VPN)* | [`kb/load-balancers-networking.md`](./kb/load-balancers-networking.md), more: [`kb/networking-more.md`](./kb/networking-more.md) |
| **Compute, Hosting, IaC & CI/CD** | Self-Hosted PaaS, VPS/Bare Metal, Managed PaaS, Serverless FaaS/Containers, Managed K8s · Declarative/Code IaC · OIDC CI/CD · Rolling/Blue–Green/Canary Rollout | 1. **Coolify / Dokploy / Kamal** *(Self-Hosted PaaS)* · 2. **Google Cloud Run / Fly.io** *(Managed Containers)* · 3. **OpenTofu / Pulumi / GitHub Actions** *(IaC & CI/CD)* | [`kb/hosting-compute-cicd.md`](./kb/hosting-compute-cicd.md), more: [`kb/platform-more.md`](./kb/platform-more.md) |
| **Security, Auth, Billing & Legal** | Session Cookies, OIDC/PKCE, API Keys, SSO/MFA, Workload OIDC/mTLS · RBAC, RLS, ABAC, ReBAC · KMS/Secrets · STRIDE, PCI Offload, OSS License Gate, GDPR/DSAR | 1. **Better Auth / Keycloak / Authentik** *(OSS Auth)* · 2. **OpenBao / Infisical / OpenFGA** *(Secrets & ReBAC)* · 3. **Stripe / Paddle / Clerk** *(Billing & Auth SaaS)* | [`kb/security-auth-payments-obs-ai.md`](./kb/security-auth-payments-obs-ai.md), more: [`kb/security-payments-monitoring-more.md`](./kb/security-payments-monitoring-more.md) |
| **Observability, Overload & DR** | Structured Logs, RED/USE Metrics, Tracing, Error Tracking, Synthetic Uptime · Timeouts/Retry-Caps/Circuit-Breakers/Load-Shedding · Backup/Restore, Pilot Light, Warm Standby, Active-Active DR | 1. **OpenTelemetry / SigNoz** *(Unified OTel)* · 2. **Grafana + Prometheus + Loki** *(OSS Stack)* · 3. **Sentry / Uptime Kuma / Better Stack** *(Errors & Uptime)* | [`kb/security-auth-payments-obs-ai.md`](./kb/security-auth-payments-obs-ai.md) |
| **Languages, Frameworks, Web & Mobile** | Languages and runtimes, server frameworks, web UI, installable web apps, cross-platform and native mobile, desktop, ready-made admin and low-code | 1. **Django / Node.js / Spring Boot** *(Server)* · 2. **React / Vue / htmx** *(Web)* · 3. **Flutter / React Native / PWA** *(Mobile)* | [`kb/languages-frameworks.md`](./kb/languages-frameworks.md), and [`kb/server-frameworks.md`](./kb/server-frameworks.md): 133 more for JavaScript, Python, PHP, Java, Kotlin, Go, Rust, Ruby, C#, Swift, Dart, Elixir, C++ and others |
| **Web Screens & UI Parts** | Screen libraries, ready parts, styling, data and forms, tables, charts, editors, build tools | 1. **Mantine / Bootstrap** *(Parts)* · 2. **TanStack Query / Zod** *(Data)* · 3. **Apache ECharts / AG Grid** *(Charts, tables)* | [`kb/web-ui-tools.md`](./kb/web-ui-tools.md) |
| **Data Access** | ORMs, query builders, migrations, APIs from a database, database programs | 1. **Prisma / Drizzle** *(TypeScript)* · 2. **SQLAlchemy / Hibernate** *(Python, Java)* · 3. **Flyway / Atlas** *(Migrations)* | [`kb/data-access-tools.md`](./kb/data-access-tools.md) |
| **Testing, Quality & Security Checks** | Browser, phone, unit and load tests, API tools, code checks, scanners, accessibility | 1. **Playwright / Vitest / pytest** *(Tests)* · 2. **k6 / Locust** *(Load)* · 3. **Trivy / Gitleaks / ZAP** *(Security)* | [`kb/testing-quality-tools.md`](./kb/testing-quality-tools.md) |
| **Data, Reports, Machine Learning & AI Apps** | Pipelines, large-scale processing, dashboards, models, AI app libraries | 1. **Dagster / dbt** *(Pipelines)* · 2. **Superset / Streamlit** *(Reports)* · 3. **scikit-learn / Vercel AI SDK** *(Models, AI apps)* | [`kb/data-ai-tools.md`](./kb/data-ai-tools.md) |
| **Phone, Desktop, Games & Devices** | Native and shared phone apps, desktop programs, game engines, small devices, browser add-ons | 1. **Jetpack Compose / SwiftUI** *(Phone)* · 2. **Avalonia / Qt** *(Desktop)* · 3. **Godot / ESP-IDF** *(Games, devices)* | [`kb/mobile-desktop-games-devices.md`](./kb/mobile-desktop-games-devices.md), [`kb/languages-more.md`](./kb/languages-more.md) |
| **Your Own Server** | Virtual machines, server systems, containers, backup, outside access without a fixed address, local https, monitoring, power | 1. **Proxmox VE / KVM** *(Virtual machines)* · 2. **restic / pgBackRest** *(Backup)* · 3. **Cloudflare Tunnel / Tailscale** *(Access)* | [`kb/own-server-virtualization.md`](./kb/own-server-virtualization.md) |
| **SMS, WhatsApp & Push** | SMS and OTP, WhatsApp, app and web push, and ways without a provider | 1. **MSG91 / Twilio** *(SMS)* · 2. **WhatsApp Cloud API** *(Chat)* · 3. **Firebase / ntfy** *(Push)* | [`kb/sms-whatsapp-push.md`](./kb/sms-whatsapp-push.md) |
| **Files: Images, PDF, Office, Video, 3D** | Photo sizes and hidden data, making and reading PDF, scans to text (OCR), Excel, signing, video, safe uploads, medical images (DICOM), building models | 1. **sharp / Gotenberg / Tesseract** *(OSS)* · 2. **imgproxy / DocuSeal** *(Own server or paid)* · 3. **Cloudflare Images / Mux / Google Document AI** *(Paid)* | [`kb/files-images-documents.md`](./kb/files-images-documents.md) |
| **Maps, GIS & Location** | Points, lines, plots and zones, satellite and drone pictures, map tiles, coordinate systems, routes, address search, vehicle tracking, field surveys | 1. **PostGIS / MapLibre / QGIS** *(OSS)* · 2. **OpenStreetMap / PMTiles** *(Open data)* · 3. **Google Maps / Mappls / ArcGIS** *(Paid)* | [`kb/maps-gis-location.md`](./kb/maps-gis-location.md) |
| **Industry Protocols** | Health (FHIR, DICOM), banks (ISO 20022), machines (Modbus, OPC UA), sensors (LoRaWAN), charging (OCPP), company files (SFTP, EDI, Peppol), message formats | 1. **HAPI FHIR / Orthanc** *(Health)* · 2. **Node-RED / Eclipse Milo** *(Machines)* · 3. **ChirpStack / SFTPGo** *(Sensors, files)* | [`kb/industry-protocols.md`](./kb/industry-protocols.md) |
| **Ready-Made Products** | ERP, stock, accounts, CRM, shop, school, clinic, hotel, restaurant, payroll, website, help desk | 1. **ERPNext / Odoo** *(Business)* · 2. **Moodle / OpenMRS / WooCommerce** *(School, health, shop)* · 3. **Shopify / Zoho / greytHR** *(Paid)* | [`kb/ready-made-products.md`](./kb/ready-made-products.md) |
| **Different Data in One System** | One home for each kind of data, copies that can be rebuilt, outbox, allowed age, files and database backed up together; repeats, order, overload and versions of messages | 1. **PostgreSQL + file storage** *(Start)* · 2. **+ search or cache as a copy** *(When a number says so)* · 3. **+ time-series or reports database** *(Large)* | [`references/data-kinds.md`](./references/data-kinds.md) |
| **AI / LLM & Modernization Modes** | Direct Inference, RAG *(Pre-Retrieval ACLs)*, Tool/Agent Loops, Batch AI, Self-Hosted GPU Serving · Brownfield *(Strangler Fig, Branch-by-Abstraction, Dual-Write Cutover)* | 1. **LiteLLM / Langfuse / Promptfoo** *(Proxy, Tracing, Evals)* · 2. **vLLM / Ollama / OpenRouter** *(Serving & Routing)* · 3. **OpenAI / Anthropic / Gemini** *(Frontier APIs)* | [`modes/ai-llm.md`](./modes/ai-llm.md) |

---

## The 12 stages

| Step | Stages | Main result |
|---|---|---|
| Understand | 1 Requirements | Approved list of features |
| Plan | 2 Load, server size and cost · 3 Architecture and plan pack | `00-PLAN-PACK.md`, flowcharts, `00-preview.html` |
| Build | 4 Data · 5 APIs and build plan · 6 Cache, load balancing, network · 7 Security · 8 Hosting, release, cost · 9 Monitoring and recovery · 10 Design review · 11 Build | Documents for builders, `AGENTS.md`, working software |
| Prove | 12 Prove and hand over | Requirement tick list, recorded test runs, handoff |

Small projects get 4 short documents, larger ones the full set. Extra modes: existing codebases and AI features.

---

## Tools (Python 3, nothing to install)

```bash
python3 scripts/project.py status <project>            # where are we, what is next
python3 scripts/project.py render <project>            # plan pack, flowcharts, clickable preview
python3 scripts/project.py fields plan                 # how to fill the project record, with examples
python3 scripts/lookup_kb.py --domain frameworks -q python   # options, licence, supported versions, source link
python3 scripts/lookup_kb.py -q valkey                 # one tool: also where, when and why to use it
python3 scripts/capacity_estimator.py --mau 25000      # online service: load, server size, cost range
python3 scripts/capacity_estimator.py --visitors 5000 --days 2 --hours 8 --station "Desk:4:10"   # event: can the desks serve everyone?
python3 scripts/prove.py <project>                     # runs the tests and records what really happened
python3 scripts/verify_handoff.py <project> --phase launch   # GO, CONDITIONAL GO or NO-GO
python3 -m unittest discover -s tests                  # tests of the skill itself
```

The checker finds missing approvals, empty documents, planned parts that were never built, versions without security fixes, default passwords and claims nobody tested. It cannot judge whether a design is wise or a test is good, or stop somebody who forges the record on purpose; people still have to look. Documents may be written in any language.

---

## Folders

```text
SKILL.md      the steps and stops          stages/      one playbook per stage
protocol/     approvals, plain language,   templates/   documents and the project record
              decisions, guardrails        references/  types of technology, signals, screen design
kb/           option tables, sources.json  scripts/     the tools above
              and fetched facts.json       tests/       automatic tests and trial cases
modes/        existing code, AI features   industries/  users, rules and mistakes of 10 fields
```

---

## Contributing & Attribution

Contributions (especially price and licence updates, new trial cases and better checks) are warmly welcome! See [`CONTRIBUTING.md`](./CONTRIBUTING.md).

- **Use freely:** You own 100% of the architecture docs and code you build for your own projects.
- **Preserve credit:** Per [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE), all copies and derivative works of this skill must retain attribution to **Rugved Jalit** and may not claim original authorship or endorsement.
