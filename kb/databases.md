# KB: Databases & Storage Options (All Major Models)

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain databases` — no web search needed.*

## 1. Relational & Distributed SQL (OLTP)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PostgreSQL** | Object-Relational (SQL) | #1 default primary DB: ACID, JSONB, FTS, PostGIS, `pgvector` | Open Source + All Clouds | **PostgreSQL License (Permissive)** — covers 85% of apps |
| **MySQL / MariaDB** | Relational (SQL) | General web OLTP, CMS, legacy LAMP/enterprise apps | Open Source + All Clouds | **GPLv2** (standard server use OK; PG preferred for rich features) |
| **SQLite / LibSQL (Turso)** | Embedded / Edge SQL | Mobile, desktop, CLI, tiny single-node or edge-replicated apps | Open Source + Managed | **Public Domain / MIT** (single-writer lock; WAL mode + Litestream backups) |
| **Neon / Supabase** | Managed Serverless Postgres | Fast launch, branching, pooling, auth/storage add-ons | Free Tier + Paid Cloud | Managed OSS Postgres (easy exit via standard `pg_dump`/logical rep) |
| **AWS RDS / Aurora / Cloud SQL** | Managed Relational DB | Production Multi-AZ Postgres/MySQL with automated PITR | Paid | Managed Cloud (Aurora = proprietary storage, higher cost; standard RDS = lower lock-in) |
| **CockroachDB** | Distributed SQL (NewSQL) | Multi-region strong ACID SQL surviving region outages | Source-Available + Paid | **⚠️ CockroachDB Software License** (not open source; complex ops; Tier 3 global scale only) |
| **YugabyteDB / TiDB** | Distributed SQL (NewSQL) | Horizontally sharded Postgres- or MySQL-compatible SQL | Open Source + Paid Cloud | **Apache-2.0** core (YugabyteDB's management parts have another licence); use only after hitting single-node PG/MySQL ceiling) |
| **Google Cloud Spanner** | Globally Distributed SQL | TrueTime global strong-consistency relational DB | Paid | Proprietary GCP (high minimum cost; Tier 3 only) |
| **Oracle DB / SQL Server** | Enterprise Relational | Existing corporate ERP/legacy enterprise estates | Commercial | Proprietary (high per-core license cost; avoid for greenfield) |

## 2. Document, Wide-Column & Key-Value Primary Stores
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **MongoDB** | Document DB | Schema-flexible nested catalogs, CMS, content hubs | Source-Available + Atlas Cloud | **⚠️ SSPL** (flag for legal; consider Postgres `JSONB` first) |
| **FerretDB** | Open Document Proxy | MongoDB-compatible API backed by PostgreSQL | Open Source | **Apache-2.0** (good escape hatch from SSPL MongoDB) |
| **Couchbase / CouchDB** | Document + Mobile Sync | Offline mobile sync (PouchDB/Couchbase Lite) & doc caching | Open Source + Paid | **Apache-2.0** (CouchDB) / **⚠️ BSL** (Couchbase) |
| **AWS DynamoDB** | Managed KV / Document | Serverless ultra-scalable single-digit-ms key-access tables | Free Tier + Paid | Proprietary AWS (rigid access patterns; hot-partition traps) |
| **Google Firestore** | Managed Document + Realtime | Mobile/web realtime sync & rapid prototypes | Free Tier + Paid | Proprietary GCP (poor complex queries; watch read-count billing!) |
| **Apache Cassandra** | Wide-Column Distributed | Massive linear write throughput, multi-region feeds/IoT | Open Source + Managed | **Apache-2.0** (high ops burden; no joins; Tier 3 write scale) |
| **ScyllaDB** | Wide-Column (C++ Cassandra) | Ultra-low-latency high-write Cassandra replacement | Source-Available + Cloud | **⚠️ Source-Available** (formerly AGPL; huge throughput per node) |

## 3. Search, Vector, Time-Series, Columnar (OLAP), Graph & Ledger
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PostgreSQL FTS / `pg_trgm`** | Built-in Full-Text Search | Day-1 search up to ~500K rows with zero extra infra | Open Source | **PostgreSQL (Permissive)** — always start here first! |
| **Meilisearch** | Full-Text + Hybrid Search | Typo-tolerant instant product/site search, easy setup | Open Source + Paid Cloud | **MIT (Core)** / **⚠️ BUSL (Enterprise sharding)** |
| **Typesense** | Full-Text + Vector Search | Fast typo-tolerant search & facets with full OSS parity | Open Source + Paid Cloud | **⚠️ GPLv3** (full feature parity self-hosted; RAM-bound index) |
| **OpenSearch** | Distributed Search & Logs | Large-scale search, facets, log analytics (ES fork) | Open Source + AWS Managed | **Apache-2.0** (heavy RAM; Tier 2–3) |
| **Elasticsearch** | Distributed Search & Logs | Full-text search, observability, enterprise search | Source-Available + Cloud | **⚠️ Elastic / SSPL / AGPL** (prefer OpenSearch for permissive OSS) |
| **Algolia** | Managed Search SaaS | Instant UI search with zero ops & strong merchandising | Free Tier + Paid | Proprietary SaaS (can get expensive fast on high search volume) |
| **`pgvector`** | Vector Extension (Postgres) | Day-1 AI RAG & semantic search up to ~1–5M vectors | Open Source | **PostgreSQL (Permissive)** — start here before separate vector DB |
| **Qdrant** | Dedicated Vector DB | High-speed filtered ANN vector search (Rust) | Open Source + Paid Cloud | **Apache-2.0** (great metadata pre-filtering for RAG ACLs) |
| **Weaviate / Milvus / Chroma** | Vector DB | Hybrid/large-scale AI embeddings & RAG pipelines | Open Source + Paid Cloud | **BSD-3** (Weaviate) / **Apache-2.0** (Milvus, Chroma) |
| **Pinecone** | Managed Vector SaaS | Zero-ops serverless vector search | Free Tier + Paid | Proprietary SaaS (higher lock-in; compare vs Qdrant/pgvector) |
| **ClickHouse** | Columnar OLAP DB | Blazing-fast real-time analytics, logs, clickstreams | Open Source + Paid Cloud | **Apache-2.0** (not for single-row OLTP updates!) |
| **DuckDB** | Embedded Columnar OLAP | Zero-server analytics directly over Parquet/S3 files | Open Source | **MIT** (incredible cost saver for mid-scale BI & exports!) |
| **BigQuery / Snowflake** | Managed Cloud Data Warehouse | Enterprise BI & petabyte SQL analytics | Paid | Proprietary SaaS (watch accidental full-table scan bills!) |
| **TimescaleDB** | Time-Series (Postgres ext) | Metrics, IoT, financial ticks with full SQL + hypertables | Open Source + Cloud | **Apache-2.0** (core) / **⚠️ TSL** (compression/advanced) |
| **VictoriaMetrics / QuestDB** | Time-Series DB | Ultra-efficient metrics (Prometheus-compat) & finance ticks | Open Source + Enterprise | **Apache-2.0** (low RAM/disk footprint vs InfluxDB) |
| **Neo4j / Memgraph / Apache AGE** | Graph DB | Deep multi-hop fraud rings, knowledge graphs, social | Open Source + Paid | **⚠️ GPLv3/Commercial** (Neo4j) / **⚠️ BSL 1.1** (Memgraph) / **Apache-2.0** (AGE on PG) |
| **KurrentDB (EventStoreDB) / immudb** | Event Store / Ledger | Native Event Sourcing streams & cryptographic audit trails | Source-Available + Paid | **⚠️ BSL 1.1** (immudb) / **⚠️ Kurrent License v1** (KurrentDB). Not open source: an append-only PostgreSQL table covers most audit needs |

## 4. Object / Blob Storage (Files, Media, Backups)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Cloudflare R2** | Managed S3-Compat Object Store | Media, uploads, backups with **$0 egress fees** | Free Tier (10GB) + Paid | Proprietary SaaS (best default for media-heavy cost control!) |
| **AWS S3 / Google Cloud Storage** | Managed Object Storage | Industry-standard durable blob storage, lifecycle tiering | Paid | Proprietary Cloud (**watch $0.09/GB egress** — always front w/ CDN) |
| **Backblaze B2 / Wasabi / DO Spaces** | Low-Cost S3-Compat Storage | Cheap off-host backups & media with low/free CDN egress | Paid (Low $/TB) | Managed S3-compatible (easy exit). Wasabi bills at least 1 TB a month and 90 days for each file, so it is a poor fit for small or daily rotating backups |
| **SeaweedFS** | Distributed Object Storage | Self-hosted S3-compatible object & file store | Open Source + Enterprise | **Apache-2.0 (Core)** — top permissive self-hosted replacement for MinIO |
| **Garage** | Lightweight S3 Object Store | Geo-distributed self-hosted S3 storage for small–mid clusters | Open Source | **⚠️ AGPLv3** (lean, active, popular MinIO replacement) |
| **MinIO** | Object Storage | *(⚠️ Community Edition is **EOL / archived**)* | Proprietary (AIStor) | **⚠️ AGPLv3** (old code). **DO NOT recommend MinIO OSS for greenfield** — use SeaweedFS, Garage, or R2 |
