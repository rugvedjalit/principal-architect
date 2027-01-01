# 05 — Data, Storage, Integrity & Lifecycle Contract

## 1. Discovered Data Workloads → Database Type Map
| Product Workload | Ideal DB Type | Day-1 Choice | Split Trigger (Later) | License / OSS Check |
|---|---|---|---|---|
| `<Core transactional entities>` | Relational | `<PostgreSQL>` | `<7-step ladder>` | `PostgreSQL (Permissive)` |
| `<User file uploads>` | Object / Blob | `<R2 / S3 / SeaweedFS>` | `Day-1 Separate` | `<Permissive / SaaS>` |

### One home, and copies that can be rebuilt
| Data | Home | Copy in | Updated by | May be how old | Rebuild command | Compared |
|---|---|---|---|---|---|---|
| `<products>` | `<PostgreSQL>` | `<Meilisearch>` | `<outbox worker, newer version wins>` | `<30 seconds, alarm at 5 minutes>` | `<manage.py rebuild_search>` | `<every night>` |

### Files
| File | Limit and checks | Sizes or formats made | Who may open it | Deleted when |
|---|---|---|---|---|
| `<product photo>` | `<10 MB, 40 megapixels, real type, hidden data removed>` | `<320, 800, 1600 px WebP>` | `<everyone, through CDN>` | `<product deleted + 30 days>` |

## 2. Entity-Relationship Diagram (Core Tables)
```mermaid
erDiagram
    TENANT ||--o{ USER : has
    TENANT ||--o{ ORDER : owns
    ORDER ||--o{ ORDER_ITEM : contains
```

## 3. Per-Workflow Data Integrity Contracts
| Critical Workflow | Isolation Level | Concurrency Control | State Machine (Allowed Transitions) | Idempotency Key Scope | Outbox / Delivery |
|---|---|---|---|---|---|
| `<e.g., Checkout / Payment>` | `Read Committed` | `Atomic conditional UPDATE / SELECT FOR UPDATE` | `draft → pending → paid → fulfilled / refunded` | `UNIQUE(tenant_id, idempotency_key)` | `Transactional Outbox (At-least-once)` |

## 4. Indexing, Connection Pooling & Zero-Downtime Migration Rules
- **Mandatory Indexes:** All foreign keys, `(tenant_id, created_at DESC)` for cursor pagination, unique idempotency & lookup keys.
- **Connection Pooling:** `<PgBouncer / Supavisor / Pool config>` — max connections `<N>`.
- **Migration Protocol:** Strictly **Expand → Deploy N-1 App → Throttled Backfill (`lock_timeout=5s`) → Contract**.
- **Display & Precision:** All timestamps stored in `TIMESTAMPTZ` (UTC); all money stored as `BIGINT` minor units + `CHAR(3)` ISO currency.

## 5. Data Lifecycle, Retention, DSAR & Backup/PITR
| Table / Bucket | Hot Retention | Archival / Purge Rule | DSAR Export / Delete Behavior |
|---|---|---|---|
| `<users / pii>` | Active | Anonymize/hard-delete ≤30d post-request | Export JSON + cascade/anonymize across DB/search/cache |
| `<audit_logs / events>` | 90 days | Archive Parquet to Object Storage; drop partition | Redact PII refs; retain legal compliance record |

- **Backup & PITR:** Automated daily snapshots + continuous WAL PITR to isolated encrypted off-host storage; target RPO `<X>`.
