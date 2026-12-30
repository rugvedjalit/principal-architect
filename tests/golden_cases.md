# Golden Anti-Overengineering & Principal Benchmark Cases

Use these 5 reference scenarios to audit and regress-test the skill whenever
making updates. Every case defines **must-have picks** and **forbidden
anti-patterns**.

---

## Case 1: Lean B2B CRUD SaaS (Solo Founder, 2K MAU, $100/mo budget)
- **Expected Tier:** `Tier 1 (MVP)`
- **Must Recommend:** Modular Monolith (Vertical Slice), Managed PostgreSQL
  (or single VPS + automated off-host PITR), Object Storage (R2/S3) if uploads
  exist, REST/tRPC, Managed Email relay, Stripe Checkout (PCI offload), Day-0
  `docker compose`, `AGENTS.md` + `BUILD-PLAN.md`.
- **FORBIDDEN (Fail if recommended Day-1):** Kubernetes, Kafka/Redpanda,
  Microservices, Elasticsearch/OpenSearch, Multi-Region Active-Active, Graph DB.

## Case 2: Spiky Consumer Media App (50K MAU, 10× Launch Bursts, Heavy Video/Photos)
- **Expected Tier:** `Tier 2 (Growth)`
- **Must Recommend:** Direct **Presigned Multipart Uploads** straight to
  zero-egress Object Storage (Cloudflare R2) + CDN + image optimization,
  async worker for media transcoding, Valkey cache + Least-Connections LB,
  Cursor pagination, egress-focused FinOps range + spend cap.
- **FORBIDDEN:** Proxying uploads through app server RAM, storing media on
  container disk, uncached S3 origin egress.

## Case 3: Regulated Multi-Tenant FinTech / Health SaaS (20K MAU, Enterprise B2B)
- **Expected Tier:** `Tier 3 (Regulated)`
- **Must Recommend:** Explicit Multi-Tenancy One-Way Door confirmation (RLS +
  automated cross-tenant BOLA tests), ACID locking + `Idempotency-Key` +
  Transactional Outbox, KMS encryption + CI OIDC + SBOM, immutable cross-region
  backups + Pilot Light/Warm Standby DR + measured restore drill, Sub-processor
  registry + **"Confirm with legal counsel / auditor"** flags, AGPL/SSPL license
  gate.
- **FORBIDDEN:** Float money columns, hand-rolled card handling, claiming formal
  SOC2/HIPAA certification without auditor, static cloud keys in CI.

## Case 4: Brownfield Legacy Monolith Modernization (Existing Messy Repo)
- **Expected Mode:** `modes/brownfield.md` triggered at Stage 1.
- **Must Recommend:** Stage-0 codebase/CVE/license audit, baseline metrics &
  characterization tests BEFORE refactoring, In-Place Hardening or Strangler
  Fig / Branch-by-Abstraction, expand-contract N-1 migrations, staged rollback
  rehearsal.
- **FORBIDDEN:** Unjustified "big-bang rewrite from scratch."

## Case 5: AI / RAG Knowledge Platform for B2B Teams (15K MAU)
- **Expected Mode:** `modes/ai-llm.md` triggered at Stage 1.
- **Must Recommend:** Token unit-economics model + hard per-tenant daily/monthly
  caps + kill switch, `pgvector` inside PostgreSQL Day-1 (split trigger >1–5M
  vectors), **pre-retrieval tenant ACL filtering** (P0), SSE streaming with
  proxy buffering disabled, pinned model versions behind thin adapter + fallback
  provider, semantic/exact cache, golden eval dataset in CI, PII redaction & ZDR
  sub-processor check.
- **FORBIDDEN:** Spinning up Pinecone on Day 1 for 50K chunks, filtering ACLs
  via LLM prompt instead of vector metadata query, uncapped autonomous tool calls.
