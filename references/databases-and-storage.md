# Databases, Storage & Data Integrity Catalog

*Internal reference covering all 23 data models + 12 execution styles. Surface ONLY matched workloads to the user.*

---

## 1. Complete Data-Model Catalog (23 Types — Compact Decision Table)

### Tier A — Core Everyday Models (Deep Evaluation)
| # | Data Model | Day-1 / Later | Use When | Avoid When | Re-evaluate / Split Trigger |
|---|---|---|---|---|---|
| 1 | **Relational (RDBMS / ORDBMS)** *(Default)* | `Day-1` | Core business entities, ACID tx, joins, relations, JSONB + extensions | Petabyte unstructured blobs/logs | Write CPU >75% after pooling+tuning → replicas/partition |
| 2 | **Object / Blob Store** | `Day-1` (if files) | Images, videos, PDFs, exports, backups, ML datasets | Querying structured fields | Never store uploads on app container disk! |
| 3 | **Key-Value (In-Memory)** | `Day-1` (≥2 replicas) / `Later` | Sessions, rate limits, hot cache, distributed locks, leaderboards | Primary durable source of truth | DB read CPU >60%, multi-instance sessions, or rate-limit sync |
| 4 | **Document-Oriented** | `Day-1` (schema-less) | Rapidly evolving deeply nested catalogs/CMS w/ minimal joins | Heavy relational joins or financial ACID | Prefer Postgres `JSONB` unless doc scale/flexibility truly demands it |
| 5 | **Search / Inverted-Index** | `Later` (FTS Day-1) | Typo-tolerant search, facets, BM25 ranking, autocomplete | <100K rows where Postgres FTS suffices | Corpus >500K rows, complex facets, or p95 search >150ms |
| 6 | **Columnar / OLAP** | `Later` | BI dashboards, event analytics, billion-row aggregations | Single-row OLTP updates | Analytics queries degrade OLTP write/read latency |
| 7 | **Time-Series (TSDB)** | `Day-1` (IoT/metrics) | High-rate timestamped measurements, rollups, TTL windows | General relational CRUD | >1,000 points/sec or retention >100M rows (start TimescaleDB/PG) |
| 8 | **Vector** | `Later` (`pgvector` Day-1) | AI RAG, semantic similarity, embeddings (HNSW/IVF) | Exact SQL/keyword filters | >1–5M vectors or p95 ANN latency >100ms → Qdrant/Weaviate |
| 9 | **Wide-Column** | `Later` (extreme) | >10K–100K writes/sec linear multi-region feeds/telemetry | Small teams, ad-hoc joins | Proven write ceiling beyond partitioned Postgres |
| 10 | **Graph (Property Graph)** | `Later` (CTE Day-1) | Deep >3-hop traversals (fraud rings, permissions, social graphs) | 1–2 hop relations | SQL recursive CTEs miss p95 latency target |

### Tier B — Specialized Domain Models (Triggered Only by Specific Signal)
| # | Data Model | Day-1 / Later | Use When | Alternative Before Adding |
|---|---|---|---|---|
| 11 | **Spatial / Geospatial** | `Day-1` (maps) | Proximity, polygons, routing, geofencing | Start with **PostGIS** extension inside PostgreSQL |
| 12 | **Event Store** | `Day-1` (ES/CQRS) | Immutable ordered domain event streams & full state replay | Append-only Postgres table + outbox for simple audit |
| 13 | **Ledger / Cryptographic Immutable** | `Day-1` (fintech/audit) | Tamper-evident hash-chained financial/compliance records | Double-entry append-only Postgres table + hash chain |
| 14 | **Multi-Model** | `Day-1` (consolidation) | Consolidating SQL + JSON + FTS + Vector + Geo in 1 engine | PostgreSQL (+ extensions) covers 80% of early polyglot needs |
| 15 | **Flat-File / Open-Table (Parquet/Iceberg)** | `Later` | Data lakehouse, zero-server analytics, bulk interchange | Object Storage + DuckDB/Parquet |

### Tier C — Niche, Scientific & Legacy Models (Awareness & Anti-Pattern Guardrails)
| # | Model | Genuine Niche | Guardrail (Do Not Pick By Mistake) |
|---|---|---|---|
| 16 | **RDF / Triple-Store** | Formal ontologies, semantic web, biomedical SPARQL | Use Relational or Property Graph for standard apps |
| 17 | **Array / Tensor / Multidimensional** | Satellite imagery, climate, genomics, MOLAP cubes | Use Columnar/Object storage for normal analytics |
| 18 | **Object-Oriented (OODBMS)** | CAD/CAM, telecom simulations | Use Relational + clean domain layer for web/SaaS |
| 19 | **Native XML** | Legal/publishing/HL7 XML standards (XQuery) | Use JSONB/Relational for normal APIs |
| 20 | **Hierarchical** | Directory trees (LDAP/AD), legacy mainframes | Use Relational adjacency/closure table |
| 21 | **Network (CODASYL)** | Legacy mainframe maintenance only | Never select for greenfield |
| 22 | **Deductive / Logic (Datalog)** | Policy engines, static analysis, complex ReBAC | Use RBAC/RLS unless formal rule inference required |
| 23 | **Object-Relational (ORDBMS)** | Relational + custom types/arrays/extensions (e.g., PostgreSQL) | Counted as default primary engine with #1 |

---

**Several kinds in one system** (polyglot persistence): one home for each kind, and how
to keep copies in step, is in [data-kinds.md](./data-kinds.md), sections 1 and 10.

---

## 2. Execution & Deployment Styles (12 Orthogonal Types)

1. **Disk-Based (B-Tree / LSM-Tree)** *(Default durable)* | 2. **In-Memory (IMDB)** *(Sub-ms volatile/cache)* |
3. **Embedded / In-Process** *(Mobile/desktop/edge/tiny single-node)* | 4. **Client–Server Single-Node + Replicas** *(Default web/SaaS)* |
5. **Distributed SQL (NewSQL)** *(Multi-region strong ACID at scale)* | 6. **Distributed NoSQL** *(Tunable consistency, huge writes)* |
7. **Compute–Storage Disaggregated** *(Scale-to-zero, instant branching)* | 8. **Streaming / Real-Time DB** *(Incremental views over live streams)* |
9. **Temporal / Bi-Temporal** *(Valid time + transaction time for insurance/finance)* | 10. **Edge / Local-First Sync (CRDT)** *(Offline mobile/collab)* |
11. **Federated / Virtual** *(Cross-DB query without ETL)* | 12. **Decentralized / Blockchain** *(Trustless multi-party settlement only — warn against unnecessary use!)*

---

## 3. Mandatory 7-Step Database Scaling Ladder (Never Skip Ahead)
1. **Query & Index Tuning** (`EXPLAIN ANALYZE`, composite/partial indexes, kill N+1s)
2. **Connection Pooling** (PgBouncer / Supavisor / RDS Proxy — mandatory for serverless or >50 conns)
3. **Caching** (HTTP/CDN + Valkey/Redis for hot reads)
4. **Vertical Scaling** (More RAM/IOPS/CPU — cheapest ops move up to large instances)
5. **Read Replicas** (Route read-only/analytics traffic off primary; accept slight replication lag)
6. **Table Partitioning & Archival** (Time/tenant partitions + move cold rows to Object Storage/Parquet)
7. **Horizontal Sharding / Distributed SQL** *(Last resort — 95% of apps never need Step 7)*

---

## 4. Per-Workflow Integrity & Migration Checklist
- **Concurrency:** Optimistic lock (`version` check) for low contention; Pessimistic (`SELECT FOR UPDATE`) or atomic conditional `UPDATE ... WHERE balance >= $1` for hot money/inventory rows.
- **Delivery:** **At-Least-Once + Idempotent Consumer** (`UNIQUE (tenant_id, idempotency_key)`) + **Transactional Outbox** for atomic DB write + event emit.
- **Zero-Downtime Migrations:** Expand (add nullable/new table) → Deploy N-1 compatible app → Throttled backfill (with `lock_timeout` + `statement_timeout`) → Contract in next release.
