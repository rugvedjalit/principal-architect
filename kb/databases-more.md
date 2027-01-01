# KB: More Databases, Search and Data Storage

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain databases -q <word>` — no web search needed.*

The first choices are in [databases.md](./databases.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Relational
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **MariaDB** | RDBMS | Existing MySQL-style apps, WordPress hosting | Open Source | **⚠️ GPL-2.0** (moves away from MySQL step by step: test before you swap) |
| **Percona Server for MySQL** | RDBMS | MySQL with free extra tools | Open Source + Paid | **⚠️ GPL-2.0** (same rules as MySQL) |
| **Firebird** | RDBMS | Existing desktop business programs | Open Source | **IDPL / IPL** (small community) |
| **H2** | RDBMS in Java | Tests and small Java tools | Open Source | **MPL-2.0 / EPL-1.0** (not for live business data) |
| **IBM Db2** | RDBMS | Banks and existing IBM systems | Paid | Proprietary (expensive, few specialists) |
| **SAP HANA** | In-memory RDBMS | SAP systems | Paid | Proprietary (only together with SAP) |
| **Microsoft Access** | Desktop database | None for new work: move the data out | Paid | Proprietary (not for several users or the web) |
| **Vitess / PlanetScale** | Splits MySQL over many servers | Very large MySQL systems | Open Source + Paid Cloud | **Apache-2.0** for Vitess, PlanetScale is a paid service |
| **Citus** | Splits PostgreSQL over many servers | Very large PostgreSQL with one clear split key | Open Source | **⚠️ AGPL-3.0** (first try one bigger server and partitions) |
| **SingleStore** | SQL for live reports | Reports on data that changes now | Paid | Proprietary (paid beyond small use) |
| **OceanBase** | Distributed SQL | Very large systems in Asia | Open Source + Paid | **Apache-2.0** (much of the help is in Chinese; has community and paid versions) |
| **Xata** | PostgreSQL service with branches | A copy of the database for each change | Open Source + Paid Cloud | **Apache-2.0** (younger than Neon) |
| **rqlite** | SQLite on several servers | Small data that must survive one broken server | Open Source | **MIT** (slow writes) |
| **Dolt** | SQL database with versions like git | Data that needs branches and history | Open Source + Paid Cloud | **Apache-2.0** (small community) |

## 2. Document, Key-Value and Many-Model
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **RavenDB** | Document database | .NET teams | Open Source + Paid | **⚠️ AGPL-3.0 or paid** |
| **SurrealDB** | Many-model database | Trying new ideas | Source-Available + Paid | **⚠️ BSL 1.1** (young: not for your main business data yet) |
| **ArangoDB** | Document and graph database | Linked documents | Source-Available + Paid | **⚠️ BSL 1.1 and own licence** (business use needs a paid agreement; the free version stops at 100 GB) |
| **RethinkDB** | Document database with live changes | None for new work | Open Source | **Apache-2.0** (**QUIET: last release in 2023**; use PostgreSQL or MongoDB) |
| **PouchDB** | Database in the browser | Apps that work offline and sync with CouchDB | Open Source | **Apache-2.0** (slow with much data) |
| **RxDB** | Database in the browser | Offline-first web and phone apps | Open Source + Paid | **Apache-2.0** core (fast storage engines are paid) |
| **PowerSync** | Sync between PostgreSQL and phones | Offline phone apps with a normal database | Open Source + Paid Cloud | **⚠️ FSL for the service, Apache-2.0 for the app part** |
| **ElectricSQL** | Sync from PostgreSQL to screens | Live, fast screens | Open Source + Paid Cloud | **Apache-2.0** (reads only: writes go through your API; the makers now aim at AI agents: check the direction first) |
| **Azure Cosmos DB** | Many-model database service | Azure apps in several regions | Paid | Proprietary (price depends on requests: design it with care) |
| **Apache HBase** | Wide-column database | Existing Hadoop systems | Open Source | **Apache-2.0** (heavy: Cassandra or ScyllaDB for new work) |
| **Google Cloud Bigtable** | Wide-column service | Very much sensor or event data on Google Cloud | Paid | Proprietary (one key only, no joins) |
| **FoundationDB** | Key-value base for databases | Building own storage systems | Open Source | **Apache-2.0** (low-level, for experts) |
| **TiKV** | Distributed key-value store | Very large key-value data | Open Source | **Apache-2.0** (for experts) |
| **etcd** | Small, very safe key-value store | Settings and locks; inside Kubernetes | Open Source | **Apache-2.0** (not for app data) |
| **RocksDB** | Storage engine library | Inside own programs | Open Source | **Apache-2.0 or GPL-2.0, your choice** (a library, not a server) |
| **LMDB** | Storage engine library | Very fast reads inside a program | Open Source | **OpenLDAP License** (one writer at a time) |
| **Fauna** | Document database service | None: move away | Paid | Proprietary (**STOPPED: the service closed on 2025-05-30**) |

## 3. Search
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Apache Solr** | Search server | Existing systems, library catalogues | Open Source | **Apache-2.0** (older way of working: OpenSearch for new work) |
| **Vespa** | Search and ranking at scale | Very large search with AI ranking | Open Source + Paid Cloud | **Apache-2.0** (much to learn) |
| **Manticore Search** | Search server with SQL | Light full-text search | Open Source | **⚠️ GPL-3.0** (small community) |
| **ParadeDB** | Search inside PostgreSQL | Better ranking without a second system | Open Source + Paid | **⚠️ AGPL-3.0** (many PostgreSQL services do not offer it) |
| **Quickwit** | Search in logs on file storage | Very many logs, cheap | Open Source | **Apache-2.0** (joined Datadog in 2025: check activity) |
| **Azure AI Search** | Search service | Azure apps | Paid | Proprietary (price per unit, all day) |

## 4. Search by Meaning (Vectors)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **LanceDB** | Vector database in files | AI search inside an app or on cheap storage | Open Source + Paid Cloud | **Apache-2.0** (younger than pgvector) |
| **Turbopuffer** | Vector and text search service | Very many vectors at low price | Paid | Proprietary (paid service only) |
| **Faiss** | Vector search library | Inside own programs | Open Source | **MIT** (a library, not a database) |

## 5. Time Series and Live Reports
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **InfluxDB** | Time-series database | Sensor data, existing users | Open Source + Paid | **MIT / Apache-2.0** for the core (version 3 core keeps only recent data fast; versions 1, 2 and 3 differ much) |
| **TDengine** | Time-series database | Factory sensors | Open Source + Paid | **⚠️ AGPL-3.0** (much of the community is Chinese) |
| **Apache IoTDB** | Time-series database | Machine data near the factory | Open Source | **Apache-2.0** (small community outside Asia) |
| **Apache Druid** | Live report database | Very many events and users | Open Source | **Apache-2.0** (many parts to run: ClickHouse first) |
| **Apache Pinot** | Live report database | Reports inside a product for very many users | Open Source | **Apache-2.0** (many parts to run) |
| **Apache Doris** | Report database | MySQL-style reports on much data | Open Source | **Apache-2.0** (smaller community outside Asia) |
| **StarRocks** | Report database | Fast joins on large data | Open Source + Paid | **Apache-2.0** (smaller community than ClickHouse) |
| **Amazon Redshift** | Data warehouse | Companies fully on AWS | Paid | Proprietary (watch the cost of always-on clusters) |
| **Microsoft Fabric / Synapse** | Data platform | Microsoft companies | Paid | Proprietary (complex prices) |
| **MotherDuck** | DuckDB as a service | Small data teams | Free Tier + Paid | Proprietary (young company) |

## 6. Graph and Special
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Dgraph** | Graph database | Existing users | Open Source | **Apache-2.0** (changed owners several times: check activity) |
| **JanusGraph** | Graph database on Cassandra or HBase | Very large graphs | Open Source | **Apache-2.0** (hard to run) |
| **Amazon Neptune** | Graph service | AWS apps with many links | Paid | Proprietary (always-on cost) |
| **TigerBeetle** | Money ledger database | Very many account bookings per second | Open Source | **Apache-2.0** (only for ledgers; PostgreSQL is enough for most) |
| **Amazon QLDB** | Ledger database | None: move away | Paid | Proprietary (**STOPPED: support ended on 2025-07-31**; use PostgreSQL with an append-only table) |

## 7. Files and Block Storage
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Ceph** | Storage over many servers | Own data centre with at least three servers | Open Source | **⚠️ LGPL-2.1** (needs specialists) |
| **RustFS** | S3-compatible file store | Trying a replacement for MinIO | Open Source | **Apache-2.0** (young: not yet for your only copy) |
| **JuiceFS** | Shared drive on file storage | Many servers that need the same folder | Open Source + Paid | **Apache-2.0** (needs a database for the file list) |
| **Longhorn** | Disks for Kubernetes | Small Kubernetes clusters | Open Source | **Apache-2.0** (only with Kubernetes) |
| **Azure Blob Storage** | File storage service | Azure apps | Paid | Proprietary (not S3-compatible; sending data out costs money) |
