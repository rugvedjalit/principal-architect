# Architecture Styles & Client Delivery Catalog

*Internal reference — surface ONLY styles triggered by Stage 1–2 signals.*

---

## 1. Macro Architecture Archetypes & Modifiers

| Style | Day-1 / Later | Use When | Avoid When | Re-evaluate / Split Trigger |
|---|---|---|---|---|
| **Modular Monolith** *(Default)* | `Day-1` | 90% of MVPs, SaaS, small–mid teams; ACID + fast iteration | >15–20 devs colliding on deploy queue | Deploy contention >3 teams or isolated scaling bottleneck |
| **Monolith + Async Workers** | `Day-1` (if jobs >1s) | Emails, PDFs, media, AI calls, webhooks, bulk imports | Pure sub-100ms CRUD with zero background work | Queue depth >500 or worker memory starves web API |
| **Layered / N-Tier Monolith** | `Day-1` (tiny only) | Tiny internal tools, simple CRUD prototypes | Growing domain complexity (becomes tangled fast) | >3 core domains → refactor to Modular Monolith |
| **Serverless / FaaS** | `Day-1` (bursty) | Spiky traffic, webhooks, cron, scale-to-zero cost priority | Long WebSockets, steady high RPS, cold-start intolerance | Steady load >50 RPS (containers become cheaper) |
| **Macro-Services / SOA** | `Later` | 2–4 coarse domains w/ distinct scaling or runtime (e.g. Python ML + TS web) | Single language/team where a module suffices | Independent SLA, language, or compliance boundary proven |
| **Microservices** | `Later` | >15–20 engineers, autonomous teams, strict fault/compliance isolation | Small teams (<10 devs) — severe network/ops/tx tax | Only after Modular Monolith boundaries are proven stable |
| **Event-Driven (EDA)** | `Later` (or Day-1 fan-out) | Multiple independent consumers react to 1 domain event | Simple 1-to-1 sync call (hides control flow) | ≥3 downstream subscribers or loose decoupling required |
| **CQRS** | `Later` | Extreme read/write asymmetry; heavy analytics slowing writes | Standard CRUD apps | Read replica + indexes still fail read/write latency SLO |
| **Event Sourcing** | `Day-1` (niche) | Financial ledgers, legal/medical state-replay & temporal audit | Normal CRUD (high schema-evolution complexity) | Regulatory/audit replay requirement |
| **Data / ML Pipeline (DAG/Stream)** | `Day-1` (data apps) | Media transcoding, ETL/ELT, RAG ingestion, stream analytics | Interactive request-response apps | Batch volume >GB/day or continuous stream transforms |
| **Microkernel / Plugin** | `Day-1` (platforms) | Marketplaces, CMS, extensible developer platforms | Fixed closed-feature SaaS | 3rd-party/custom extension ecosystem required |
| **Local-First / Offline-First** | `Day-1` (offline) | Field mobile apps, collaborative editors, spotty internet | Always-online web SaaS (CRDT/conflict complexity) | Offline read/write is a core user requirement |
| **Space-Based / Grid** | `Later` (extreme) | Flash sales, ticket drops, extreme burst write contention | Normal web scale | Central DB write lock ceiling exceeded despite queuing |
| **Peer-to-Peer / Mesh (WebRTC)** | `Day-1` (media) | Live audio/video/screen share, low-latency P2P | Standard client-server apps | Real-time media streaming required |
| **Multi-Tenant Modifier** | `Day-1` (B2B SaaS) | Shared DB+RLS (default) vs Schema-per-tenant vs DB-per-tenant | Single-tenant consumer app | Enterprise whale demands physical isolation or residency |

*(Modifiers like Service Mesh, Cell-Based Architecture, and BFF are applied only at Tier 2–3 when multi-service or multi-client friction appears.)*

---

## 2. Internal Code Architecture (Optimized for AI Coding Agents)

| Pattern | Best For | Why It Matters for AI Agents |
|---|---|---|
| **Vertical Slice Architecture** *(Default)* | Most SaaS, APIs, full-stack apps | Each feature lives in 1 self-contained folder; prevents agents breaking unrelated modules |
| **Hexagonal (Ports & Adapters) / Clean** | Complex business rules, multi-vendor swaps | Isolates domain logic from DB/PSP/LLM SDKs so vendor exit is a single adapter swap |
| **Domain-Driven Design (DDD)** | Finance, logistics, healthcare | Clear aggregate boundaries & invariants stop cross-module data corruption |
| **BFF (Backend-for-Frontend)** | Web + Mobile + Admin with very different payloads | Keeps client-specific aggregation out of core domain services |

---

## 3. Client & Frontend Delivery Architecture

| Delivery Type | Day-1 / Later | Use When | Mandatory Engineering Consequences |
|---|---|---|---|
| **SSR (Server-Side Rendered)** | `Day-1` | Public SEO + personalized/auth pages | Origin compute scaling, careful CDN cache `Vary`, fast TTFB |
| **SSG / ISR (Static / Incremental)** | `Day-1` | Marketing, docs, catalogs, blogs | Near-zero compute cost, CDN immutable assets, on-demand revalidation |
| **CSR / SPA** | `Day-1` | Authenticated SaaS dashboards, internal tools | Static CDN hosting, strict bundle budget (<250KB gz initial), API CORS/CSRF |
| **Edge-Rendered / Islands** | `Later` | Global sub-100ms public apps | Edge runtime limits (no heavy Node native modules); co-locate read data |
| **PWA** | `Day-1` (mobile web) | Installable web app, light offline caching | Service Worker cache invalidation hygiene (never trap stale JS bundles!) |
| **Cross-Platform / Native Mobile** | `Day-1` (mobile) | Push notifications, camera/GPS, offline store | API backward-compatibility ≥2 versions (users don't auto-update!), push token rotation |
| **Desktop (Tauri / Electron)** | `Day-1` (desktop) | Local files, OS hooks, offline power tools | Signed auto-updates, local encrypted credential storage |
| **Headless API / CLI / SDK** | `Day-1` (dev tools) | Developer platforms, B2B integrations | Strict OpenAPI versioning, deprecation headers, idempotent endpoints |

**Universal Data-Display Rules:** Always persist timestamps in **UTC** (ISO-8601), money in **integer minor units + ISO-4217 currency code** (never floats), optimize images at edge/CDN, and baseline **WCAG 2.1 AA** accessibility.
