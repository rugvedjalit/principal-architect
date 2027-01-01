# Master Feature, Lifecycle & Risk Signal Detector (Gap-Filler Table)

Scan the user's product description and workspace against this table in Stage 1.
Surface **ONLY matched rows** to the user; load only the referenced catalog/mode.

| # | Signal (What User Mentions or Implies) | Hidden Engineering Workload Uncovered | Stage(s) | Load File |
|---|---|---|---|---|
| 1 | Existing codebase / running app / legacy DB | Brownfield audit, CVE scan, strangler seam, zero-downtime cutover | 1, 3, 4, 8 | `modes/brownfield.md` |
| 2 | AI chat, RAG, embeddings, agents, summarization | Token unit cost + caps, model pinning/fallback, RAG ACLs, PII redaction, evals | 1, 3, 5, 8, 9 | `modes/ai-llm.md` |
| 3 | Users, accounts, roles, teams, organizations | AuthN/AuthZ, RBAC/RLS, session rotation, passwordless/SSO, audit log | 3, 4, 7 | `references/security-auth-legal.md` |
| 4 | B2B SaaS / multiple customer companies | Multi-tenancy isolation (One-Way Door), tenant offboarding, noisy-neighbor limits | 3, 4, 7 | `references/databases-and-storage.md` |
| 5 | Money, checkout, credits, inventory, seats, bookings | ACID transactions, locking/FSM, `Idempotency-Key`, reconciliation, PCI offload | 4, 5, 7 | `references/databases-and-storage.md` |
| 6 | Subscriptions, usage billing, marketplace payouts | PSP (Stripe/Paddle/Razorpay), webhooks, dunning, metering, failed-payment SLO | 1, 5, 7 | `references/security-auth-legal.md` |
| 7 | Photos, PDF, video, audio, scans, Excel or other files, in or out | File storage apart from the database, checks, sizes, hidden photo data, text reading (OCR), virus scan, backup of files, delivery cost | 2, 3, 4, 5, 6 | `references/data-kinds.md` sections 2 to 5, `lookup_kb.py --domain files` |
| 8 | Search bar, typo tolerance, autocomplete, filters | Full-text search (Postgres FTS Day-1 → Meilisearch/Typesense on trigger) | 4 | `references/databases-and-storage.md` |
| 9 | Semantic search, "find similar", recommendations | Vector search (`pgvector` Day-1 → Qdrant/Weaviate on trigger) | 4 | `references/databases-and-storage.md` |
| 10 | Maps, GIS, plots, land, survey, drones, "near me", delivery zones, live location | PostGIS, coordinate systems, map tiles, base-map terms and credit, accuracy, private location data | 2, 3, 4 | `references/data-kinds.md` section 6, `lookup_kb.py --domain maps` |
| 11 | Sensors, machines, meters, vehicles, metrics | Time-series storage, late and double values, averages, "no data" alarm, MQTT, machine protocols behind a gateway | 3, 4, 5 | `references/data-kinds.md` section 7, `lookup_kb.py --domain protocols` |
| 12 | Admin analytics, BI dashboards, clickstreams | OLTP→OLAP separation (read replica / DuckDB / ClickHouse on trigger) | 4 | `references/databases-and-storage.md` |
| 13 | Deep fraud rings, multi-hop social/knowledge graphs | Graph DB or SQL recursive CTEs (start SQL unless >3-hop hot traversal) | 4 | `references/databases-and-storage.md` |
| 14 | Strict legal/financial tamper-proof audit trail | Append-only ledger / event store + immutable log retention | 4, 7 | `references/databases-and-storage.md` |
| 15 | Tasks > 1–2s (PDFs, emails, video, scraping, exports) | Background worker split + job queue + retries + DLQ | 3, 5 | `references/comms-transfer-email.md` |
| 16 | Live notifications, AI streaming, order tracking | SSE (1-way default) with proxy buffering disabled & reconnect | 5, 6 | `references/comms-transfer-email.md` |
| 17 | Live chat, multiplayer, collaborative editing | WebSockets + Redis/Valkey pub/sub fan-out + heartbeats + Least-Conn LB | 5, 6 | `references/comms-transfer-email.md` |
| 18 | Voice/video calls, screen sharing | WebRTC + TURN/STUN relays (managed media infra) | 5 | `references/comms-transfer-email.md` |
| 19 | Third-party integrations (Stripe, GitHub, Slack) | Inbound webhook HMAC + fast 2xx + queue; outbound signed retries + circuit breaker | 5, 7, 9 | `references/comms-transfer-email.md` |
| 20 | Transactional emails (OTP, receipts, alerts) | Managed email relay (no raw VPS SMTP) + SPF/DKIM/DMARC + suppression + warm-up | 5 | `references/comms-transfer-email.md` |
| 21 | SEO pages, landing/catalog pages, global users | SSR/SSG/ISR + CDN/edge caching + asset versioning + image optimization | 3, 6 | `references/architecture-and-client.md` |
| 22 | Offline mobile/field app or flaky internet | Embedded local DB + Local-First/CRDT sync + conflict policy | 3, 4 | `references/architecture-and-client.md` |
| 23 | Multi-currency, international users, scheduling | UTC storage, integer minor-unit money (no floats!), i18n/timezone handling | 3, 4 | `references/architecture-and-client.md` |
| 24 | High read/write ratio (>10:1) or spiky traffic | Multi-layer caching (HTTP/CDN/Valkey), stampede locks, burst autoscaling | 6 | `references/cache-lb-network.md` |
| 25 | ≥2 app replicas or zero-downtime SLA (≥99.9%) | L7 Load Balancer, stateless sessions, connection draining, Multi-AZ, expand-contract | 6, 8, 9 | `references/cache-lb-network.md` |
| 26 | Global low-latency or survive full-region outage | GSLB/Geo-DNS, Anycast, Pilot Light / Warm Standby / Active-Active DR | 6, 9 | `references/cache-lb-network.md` |
| 27 | **Lifecycle:** Bulk CSV/data imports & exports | Streaming/chunked async workers, schema validation, row-error report, signed download | 4, 5 | `references/comms-transfer-email.md` |
| 28 | **Lifecycle:** Account deletion / "give me my data" | DSAR export job, cascading delete/anonymization across DB/search/cache/storage | 4, 7 | `references/security-auth-legal.md` |
| 29 | **Lifecycle:** Admin support / user impersonation | Scoped admin SSO + MFA, time-boxed impersonation, immutable audit trail | 7 | `references/security-auth-legal.md` |
| 30 | **Abuse:** Public signup, free tier, user URLs | Strict rate limiting, bot defense, per-user quotas, SSRF egress allowlist | 7, 8 | `references/security-auth-legal.md` |
| 31 | **Compliance:** EU (GDPR), Health (HIPAA), Gov, FinTech | Residency, KMS/field encryption, sub-processor list, DPA, flag **"Confirm w/ counsel"** | 7 | `references/security-auth-legal.md` |
| 32 | **OSS / Self-Hosted Preference** | License gate (block unapproved AGPL/SSPL/BSL), CVE/bus-factor/ops staffing scorecard | 4, 8 | `references/hosting-oss-scorecard.md` |
| 33 | Event, camp, clinic, exam, counter or any place with desks and opening hours | Can the desks serve everyone (people × minutes)? Arrival waves, token and queue rules, no-shows, walk-ins, closing time | 1, 2 | `scripts/capacity_estimator.py --visitors` |
| 34 | "We have our own server / computer / data centre" | Virtual machine size, UPS, outside backup, https on a local network, reaching it from outside, who repairs it | 1, 2, 8 | `kb/own-server-virtualization.md` |
| 35 | SMS, OTP, WhatsApp or push messages | Provider registration and templates (weeks of lead time in some countries), cost per message, delivery reports, opt-in | 1, 5, 8 | `kb/sms-whatsapp-push.md` |
| 36 | QR or barcode, printing slips, scanners, TV displays | Camera needs https; which printer and paper; typing fallback; what the display shows about private people | 1, 3 | `references/architecture-and-client.md` |
| 37 | Many people behind one internet connection (office, school, event) | Rate limits by account or device, not only by address; local copy of pages; load test from one address | 5, 7, 12 | `references/security-auth-legal.md` |
| 38 | Staff with little training, several languages, older people | Large simple screens, local language, paper or phone alternative, half-hour training plan | 1, 3 | `references/architecture-and-client.md` |
| 39 | Several different kinds of data in one system | One home for each kind, copies with an age limit and a rebuild, files and database backed up together | 3, 4 | `references/data-kinds.md` sections 1 and 10 |
| 40 | Hospital machines, banks, factories, sensors far away, big-company orders, night files | Protocol forced by a partner (FHIR, DICOM, ISO 20022, Modbus, OPC UA, LoRaWAN, SFTP, EDI), test system, adapter | 1, 3, 5 | `references/comms-transfer-email.md`, `lookup_kb.py --domain protocols` |
| 41 | Invoices, certificates, tickets, letters | PDF from a template in a worker, fixed copy of the data, numbering, fonts for the script, check page with QR | 3, 4 | `references/data-kinds.md` section 3 |
| 42 | CCTV, courses, recorded lessons, reels | Video sizes, delivery cost per minute watched, subtitles, how long to keep | 2, 3, 4 | `references/data-kinds.md` section 5 |
| 43 | "Like ERP / Shopify / Moodle", accounts, payroll, school office, hospital system | A ready-made product may be cheaper than building | 1, 3 | `lookup_kb.py --domain readymade` |
