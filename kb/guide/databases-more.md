# Where, when and why: databases-more

One row for each tool in [`../databases-more.md`](../databases-more.md), which has the use, the price and the licence.

## 1. Relational

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **MariaDB** | WordPress, PHP apps | Your hoster or product offers it | Fully open, run by a foundation; PostgreSQL for new own systems |
| **Percona Server for MySQL** | Large MySQL systems | You need backup and measuring tools without licence fee | MySQL with extras that Oracle sells; no gain for small sites |
| **Firebird** | Desktop business programs | Existing Delphi programs | Small and needs little care; PostgreSQL has far more help |
| **H2** | Java tests, demos | No database may be installed | Starts inside the program; test on the real database too |
| **IBM Db2** | Banks, IBM computers | Already in the house | Very strong on IBM machines; expensive elsewhere |
| **SAP HANA** | SAP systems | SAP demands it | Made for SAP; no reason alone |
| **Microsoft Access** | One person's old lists on one computer | Until the data is in a real database | Not better for new work: no web and trouble with several users; use PostgreSQL with NocoDB or Appsmith |
| **Vitess / PlanetScale** | Very large MySQL systems | One MySQL server is proven too small | Splits tables while the app runs; more rules for queries |
| **Citus** | Very large PostgreSQL | Every table has the same customer key | Stays PostgreSQL; not needed below several TB |
| **SingleStore** | Live reports | Write and report on the same fresh data | One system for both; paid |
| **OceanBase** | Payments at huge scale | Large company in Asia | Proven at very large size; hard for others |
| **Xata** | Development with PostgreSQL | Each change needs an own copy of data | Copies in seconds; same idea as Neon |
| **rqlite** | Small systems at several places | Few writes, must survive one failure | Much simpler than a cluster of large databases; slow writes |
| **Dolt** | Price lists, reference data | You need history, branches and review of data | Git for tables; slower than MySQL |

## 2. Document, Key-Value and Many-Model

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **RavenDB** | .NET apps with documents | Team is .NET and likes documents | Full transactions and a good screen; few people know it |
| **SurrealDB** | New projects that may take risks | Trying documents and links in one | Many models in one language; PostgreSQL is far safer |
| **ArangoDB** | Linked documents | Graph and documents together | One language for both; licence limits business use |
| **RethinkDB** | Only where it already runs | Until you have moved away | Was early with live queries; quiet since 2023, so use PostgreSQL with live updates, or MongoDB |
| **PouchDB** | Web apps without internet | CouchDB on the server | Syncs by itself; slow with much data |
| **RxDB** | Web and phone apps without internet | Screens must follow local data | Works with many servers, PouchDB only with CouchDB; fast storage is paid |
| **PowerSync** | Phone apps without internet | Your data is in PostgreSQL | Keeps PostgreSQL, Couchbase would replace it; one more service |
| **ElectricSQL** | Fast live web screens | Much reading, data in PostgreSQL | Sends only changes; writing goes another way |
| **Azure Cosmos DB** | Azure apps worldwide | Several regions with one service | Near the users everywhere; price must be planned |
| **Apache HBase** | Hadoop systems | Already there | Huge tables on Hadoop; Cassandra needs less around it |
| **Google Cloud Bigtable** | Google Cloud | Very many values per second by one key | No care at huge size; no joins |
| **FoundationDB** | Base for own databases | You build a database | Very strict and tested; not for apps directly |
| **TiKV** | Large key-value data | You build on it, or use TiDB | Safe over many servers; for experts |
| **etcd** | Settings of clusters | Kubernetes or a lock between servers | Never gives two answers; only for small data |
| **RocksDB** | Inside programs | You need fast own storage | Good with many writes; SQLite is easier |
| **LMDB** | Inside programs | Mostly reading | Very fast reading and tiny; one writer |
| **Fauna** | Nowhere any more | The service is closed since May 2025 | Not available; move saved data to PostgreSQL or DynamoDB |

## 3. Search

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache Solr** | Libraries, archives | Already there | Mature text search; OpenSearch has more new tools |
| **Vespa** | Very large search and suggestions | Ranking with own models on billions | Search and AI ranking in one; too much for a shop |
| **Manticore Search** | Own small server | Large text, little memory | Light and speaks SQL; small community |
| **ParadeDB** | Inside PostgreSQL | PostgreSQL search ranks badly | No second system to keep equal; needs its extension |
| **Quickwit** | Logs | Very many logs, rare searches | Logs lie in cheap storage; slow for live search boxes |
| **Azure AI Search** | Azure apps | Documents and AI on Azure | Text and meaning search ready; always-on price |

## 4. Search by Meaning (Vectors)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **LanceDB** | AI apps, desktop tools | No server wanted | Vectors in files; pgvector if you have PostgreSQL |
| **Turbopuffer** | AI products with many customers | Very many vectors, rarely asked | Storage is cheap because data lies in files; paid only |
| **Faiss** | Inside Python or C++ | Research, own engine | Fastest building block; no storage or rights |

## 5. Time Series and Live Reports

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **InfluxDB** | Sensors, existing users | Already there | Simple start for values over time; versions differ a lot |
| **TDengine** | Factories | Very many equal machines | Made for device data and small on disk; TimescaleDB is more general |
| **Apache IoTDB** | Near machines | Data is gathered at the factory | Strong compression and sync to the centre; few users elsewhere |
| **Apache Druid** | Live dashboards for many users | Events every second and many viewers | Fast at many questions; ClickHouse is easier |
| **Apache Pinot** | Reports inside your product | Thousands of customers ask at once | Answers many users quickly; many parts to run |
| **Apache Doris** | Company reports | MySQL people, joins | Easy for MySQL users; ClickHouse has more help |
| **StarRocks** | Company reports | Many joins on large tables | Joins better than ClickHouse; fewer users |
| **Amazon Redshift** | Reports on AWS | All data is on AWS | Close to S3 and AWS rights; BigQuery needs less care |
| **Microsoft Fabric / Synapse** | Reports in Microsoft companies | Power BI is used | One place with Power BI; prices are hard to read |
| **MotherDuck** | Small data teams | DuckDB files must be shared | DuckDB with sharing and little cost; young |

## 6. Graph and Special

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Dgraph** | Graph apps | Already there | Spreads graphs over servers; owners changed, so check first |
| **JanusGraph** | Very large graphs | Cassandra is already there | Open and very large; hard to run |
| **Amazon Neptune** | Graphs on AWS | Links matter and AWS is set | No care; Neo4j has better tools |
| **TigerBeetle** | Payment companies | Very many bookings per second | Made only for debit and credit, so very safe and fast |
| **Amazon QLDB** | Nowhere any more | Support ended in July 2025 | Not available; an append-only table in PostgreSQL does the job |

## 7. Files and Block Storage

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Ceph** | Own data centre | Three or more servers, disks for many systems | Files, disks and S3 in one; needs specialists |
| **RustFS** | Own S3 storage | Trying | Feels like MinIO with an open licence; too young for the only copy |
| **JuiceFS** | Many servers, one folder | Programs need a normal folder on cloud storage | Looks like a disk; needs a database too |
| **Longhorn** | Small Kubernetes | Pods need disks that survive | Easier than Ceph; slower |
| **Azure Blob Storage** | Azure apps | Everything is on Azure | Fits Azure rights; tools for S3 do not fit directly |
