# Hosting, 3-Tier Tech Matrices (OSS / Managed-OSS / Paid) & OSS Scorecard

*Internal reference — compare all 3 tiers per matched pillar, score OSS health, and declare ONE contextual #1 Best Pick.*

---

## 1. Selection Rule (Which Ecosystem Tier Wins?)

| Tier | Best Fit | Watch-Outs |
|---|---|---|
| **Open-Source (Self-Hosted)** | Tight budget, strict data residency/privacy, Linux/Docker comfort, predictable high bandwidth | Team owns patches, HA, upgrades, monitoring, and off-host encrypted backups |
| **Managed Open-Source (Hybrid)** *(Default Sweet Spot)* | Fast launch + low ops + clean escape hatch to self-host later | Verify underlying engine is standard (e.g., standard Postgres, Valkey, S3 API) |
| **Paid / Proprietary SaaS** | Tiny team, zero ops time, high-risk commodities (payments, email, global CDN, enterprise SSO) | Model 10×/100× bill & exit cost before locking in |

---

## 2. Complete 3-Tier Comparison Matrix

| Layer | Open-Source (Self-Hosted) | Managed Open-Source (Hybrid) | Paid / Proprietary SaaS & Cloud |
|---|---|---|---|
| **Compute / PaaS** | Coolify, Dokploy, Kamal, Docker Compose, k3s *(on Hetzner/VPS)* | Fly.io, Managed K8s (DOKS/EKS/GKE — Tier 3) | Railway, Render, Vercel, AWS ECS/Lambda, GCP Cloud Run |
| **Relational DB** | PostgreSQL, MySQL/MariaDB, SQLite *(w/ pgBackRest/WAL-G)* | Neon, Supabase, AWS RDS/Cloud SQL Postgres, Turso | AWS Aurora, CockroachDB Cloud, Cloud Spanner |
| **Document DB** | PostgreSQL JSONB, FerretDB, MongoDB *(⚠️ SSPL)* | MongoDB Atlas | Firestore, AWS DynamoDB, Cosmos DB |
| **Cache / KV** | **Valkey** *(BSD — preferred)*, Dragonfly *(⚠️ BSL)*, Memcached | Upstash, AWS ElastiCache (Valkey), Redis Cloud | Cloudflare KV, DynamoDB DAX |
| **Object Storage** | **SeaweedFS** *(Apache-2.0 — top OSS pick)*, **Garage** *(⚠️ AGPLv3)* *(⚠️ MinIO OSS is EOL — avoid)* | Backblaze B2, DigitalOcean Spaces, Wasabi *(S3 API)* | **Cloudflare R2** *(zero egress!)*, AWS S3, GCS |
| **Full-Text Search** | PostgreSQL FTS, **Meilisearch** *(MIT)*, **Typesense** *(GPLv3)*, OpenSearch *(Apache-2.0)* | Meilisearch Cloud, Typesense Cloud, AWS OpenSearch | Algolia |
| **Time-Series / OLAP** | TimescaleDB *(Apache/TSL)*, **ClickHouse** *(Apache-2.0)*, **DuckDB** *(MIT)* | Timescale Cloud, ClickHouse Cloud, Tinybird | BigQuery, Snowflake |
| **Vector / AI Search** | **pgvector** *(PG ext)*, **Qdrant** *(Apache-2.0)*, Weaviate *(BSD)*, Milvus | Qdrant Cloud, Supabase pgvector, Weaviate Cloud | Pinecone |
| **Job Queues** | **pg-boss / River** *(PG)*, **BullMQ** *(MIT)*, Celery, RabbitMQ *(MPL)* | Upstash QStash, Trigger.dev, CloudAMQP, Inngest | AWS SQS, GCP Cloud Tasks |
| **Event Streaming** | Apache Kafka *(Apache-2.0)*, **NATS JetStream** *(Apache-2.0)*, Redpanda *(⚠️ BSL)* | Confluent Cloud, AWS MSK, Synadia | AWS Kinesis, Google Pub/Sub |
| **LB / Reverse Proxy** | **Caddy** *(Apache-2.0, auto-TLS)*, Nginx, HAProxy, Traefik, Envoy | Kong Konnect, Fly Proxy | AWS ALB/NLB, GCP Cloud LB, Cloudflare |
| **DB Pooler / Proxy** | **PgBouncer** *(ISC)*, PgCat, ProxySQL | Supabase Supavisor, Neon Pooler | AWS RDS Proxy |
| **CDN & Edge** | Varnish, Caddy *(origin)* | Bunny.net *(low cost)* | **Cloudflare** *(generous free tier)*, CloudFront, Fastly |
| **Auth & Identity** | **Better Auth** *(MIT lib)*, Keycloak *(Apache-2.0)*, Authentik, SuperTokens | Supabase Auth, Ory Network | Clerk, Auth0, WorkOS *(Enterprise SSO)*, Cognito |
| **Observability** | Grafana + Prometheus + Loki + Tempo, **SigNoz**, **Uptime Kuma** *(MIT)*, **GlitchTip** *(MIT)* | Grafana Cloud, Sentry *(⚠️ FSL)*, Better Stack, SigNoz Cloud | Datadog, New Relic, Honeycomb, CloudWatch |
| **IaC & CI/CD** | **OpenTofu** *(MPL)*, Pulumi *(Apache-2.0)*, Woodpecker CI, GitLab CE | GitLab SaaS, Terraform Cloud *(⚠️ BSL)* | GitHub Actions, AWS CodePipeline |
| **Secrets** | **OpenBao** *(MPL)*, **SOPS + Age** *(MPL/BSD)*, Infisical *(MIT core)* | Infisical Cloud, Doppler, HCP Vault | AWS Secrets Manager, GCP Secret Manager |
| **Email Relay** | *(⚠️ Avoid raw VPS SMTP)* Postal *(only w/ deliverability expert)* | Amazon SES *(ultra-low cost)* | Resend, Postmark, SendGrid |
| **Payments** | Lago *(metering only — still requires PSP!)* | — | Stripe, Paddle / Lemon Squeezy *(MoR)*, Razorpay |
| **AI / LLM Stack** | vLLM / Ollama *(Apache/MIT)*, **LiteLLM** *(MIT)*, **Langfuse** *(MIT)* | OpenRouter, Fireworks, Groq, Langfuse Cloud | OpenAI, Anthropic, Google Gemini, AWS Bedrock / Vertex |

---

## 3. OSS Health & FinOps Due-Diligence Scorecard
Before recommending **any** self-hosted OSS component, verify all 6 items:
1. **License:** Permissive (`MIT`/`Apache-2.0`/`BSD`/`ISC`) vs. Copyleft/Source-Available (`AGPL`/`SSPL`/`BSL` → flag!).
2. **Security & CVE Cadence:** Active security advisories and timely patches.
3. **Bus Factor & Maturity:** Multiple active maintainers, production track record.
4. **Ops & HA Staffing Cost:** Hours/month required for upgrades, backups, and failover (hidden cost!).
5. **Hidden Cloud Costs:** Always price **non-prod/staging, DR replicas, backups, NAT Gateway, cross-AZ traffic, egress, and log ingestion** alongside base compute.
6. **Exit Path:** Standard wire protocol (Postgres/S3/Valkey/OpenTelemetry) guarantees low exit cost.
