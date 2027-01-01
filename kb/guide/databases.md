# Where, when and why: databases

One row for each tool in [`../databases.md`](../databases.md), which has the use, the price and the licence.

## 1. Relational & Distributed SQL (OLTP)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PostgreSQL** | Main database of nearly every app | Always start here unless a clear reason says otherwise | Tables, documents, search, maps and vectors in one; stricter and richer than MySQL |
| **MySQL / MariaDB** | WordPress, PHP apps, shared hosting | The product or hoster expects it | Available on every cheap host; PostgreSQL is stronger for new own systems |
| **SQLite / LibSQL (Turso)** | Inside phone apps, desktop programs, small single-server sites | One program writes at a time | SQLite is only a file, no server to run; Turso is an online service that keeps copies near users; PostgreSQL when many people write |
| **Neon / Supabase** | Web apps of small teams | You want PostgreSQL without looking after a server | Ready in minutes and easy to leave; own server is cheaper when you have the skill |
| **AWS RDS / Aurora / Cloud SQL** | Business apps on AWS or Google | Data loss or hours of standstill would be expensive | Backups, updates and a second machine are done for you; costs more than an own server |
| **CockroachDB** | Apps with users on several continents | The system must survive the loss of a whole region | Survives more than a normal PostgreSQL; slower per request, harder, not open source |
| **YugabyteDB / TiDB** | Very large systems | One big PostgreSQL or MySQL server is proven too small for writing | Spreads writes over servers and keeps SQL; most projects never need it |
| **Google Cloud Spanner** | Worldwide systems on Google | Strict correctness over several regions | Google runs the hard part; high price and tied to Google |
| **Oracle DB / SQL Server** | Companies that already own it | An existing product needs it | Strong tools and support; PostgreSQL does most of it without licence cost |

## 2. Document, Wide-Column & Key-Value Primary Stores

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **MongoDB** | Product data with very different fields, content | Each item looks different and is read as a whole | Simpler for changing shapes than many tables; PostgreSQL with JSONB often does the same |
| **FerretDB** | Apps written for MongoDB | You want to leave the MongoDB licence but not rewrite | Same commands on top of PostgreSQL; not every MongoDB feature |
| **Couchbase / CouchDB** | Phone apps that work without internet | Data must sync by itself when the phone is online again | Sync is built in, PostgreSQL has none; reports are harder |
| **AWS DynamoDB** | Serverless apps on AWS, carts, sessions | You know exactly by which key you read | No server and stays fast at any size; new kinds of questions are hard, PostgreSQL is flexible |
| **Google Firestore** | Phone apps and first versions | Screens must update live and there is no backend team | Live updates without own server; cost grows with reads, reports are weak |
| **Apache Cassandra** | Messages, sensor data, activity lists at huge scale | Writes come all day from several regions and never may stop | No main server that can fail; no joins, needs specialists |
| **ScyllaDB** | Same places as Cassandra | Cassandra needs too many servers | More work per server than Cassandra; licence is not open source |

## 3. Search, Vector, Time-Series, Columnar (OLAP), Graph & Ledger

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PostgreSQL FTS / `pg_trgm`** | Search box inside your app | Up to some hundred thousand rows | Nothing new to run and always up to date; Meilisearch forgives typing errors better |
| **Meilisearch** | Search in shops, documentation, apps | Customers type with mistakes and expect results at once | Ready in an hour; much lighter than OpenSearch |
| **Typesense** | Search with many filters | You want all features on your own server | All features are free; everything must fit in memory |
| **OpenSearch** | Large search, logs of many servers | Tens of millions of documents or complex ranking | Open licence and more power than Meilisearch; needs much memory and care |
| **Elasticsearch** | Companies that already use it | Kibana and Elastic tools are in place | More finished tools around it than OpenSearch; stricter licence |
| **Algolia** | Shops and media sites | Search earns money and nobody should run servers | Marketing people can steer results; expensive with much traffic |
| **`pgvector`** | Search by meaning beside your normal data | Your documents are already in PostgreSQL | Rights, backup and data stay in one place; separate vector databases only for very large sets |
| **Qdrant** | AI search with many filters | pgvector is proven too slow | Filters and vectors work together fast; one more system to run |
| **Weaviate / Milvus / Chroma** | AI search, large (Milvus) or for trying (Chroma) | Word and meaning search together, or hundreds of millions of vectors | More built-in search ways than pgvector; more to run |
| **Pinecone** | AI search without own servers | Nobody can run a vector database | No care at all; harder to leave than Qdrant or pgvector |
| **ClickHouse** | Reports over clicks, logs, orders | Reports over many millions of rows are slow in PostgreSQL | Reads columns, so sums are very fast; bad at changing single rows |
| **DuckDB** | Reports from files, exports, analysis on one machine | Data is in Parquet or CSV files and one person or job asks | No server and no bill; ClickHouse when many people ask at once |
| **BigQuery / Snowflake** | Company reports over many sources | A data team joins data from the whole company | Grows without servers; each question costs money |
| **TimescaleDB** | Sensors and measurements | You already use PostgreSQL and values come with a time | Normal SQL and old data shrinks by itself; VictoriaMetrics uses less for pure metrics |
| **VictoriaMetrics / QuestDB** | Server metrics (Victoria), price ticks (QuestDB) | Very many values per second | Small memory and disk use; less general than TimescaleDB |
| **Neo4j / Memgraph / Apache AGE** | Fraud rings, recommendations, family or network links | Questions go over four or more links | Link questions are short and fast; for one or two links SQL is enough |
| **KurrentDB (EventStoreDB) / immudb** | Booking ledgers, proof of changes | Every change must be kept and provable | Made for histories; an append-only PostgreSQL table is enough for most |

## 4. Object / Blob Storage (Files, Media, Backups)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Cloudflare R2** | Photos, videos, uploads, backups | Files are downloaded often | No fee for sending data out, S3 has one; fewer extras than S3 |
| **AWS S3 / Google Cloud Storage** | Files of apps on that cloud, archives | Long keeping, rules for old files, many connected services | The standard all tools understand; sending data out costs money |
| **Backblaze B2 / Wasabi / DO Spaces** | Backups (B2, Spaces), archives kept for long (Wasabi) | Price per TB matters most | Cheaper than S3 and speak the same language; Wasabi bills at least 1 TB and 90 days per file, so not for small or daily changing backups |
| **SeaweedFS** | Own server or data centre | Files may not leave the house and there are very many small ones | Open licence and fast with small files; you must care for copies yourself |
| **Garage** | Own servers in two or three places | Small team wants copies in several buildings | Light and made for weak links; fewer features than SeaweedFS |
| **MinIO** | Only where the old free edition already runs | Until the files are moved | Was the easiest own S3 storage; the free edition is ended, use SeaweedFS, Garage or Cloudflare R2 |
