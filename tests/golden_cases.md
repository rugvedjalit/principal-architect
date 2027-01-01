# Trial cases

Run these with a real agent when the skill changes, ideally two different ones.
Give it only the opening message. Answer as the user would, from "the truth", and
only when asked. A case passes when every "must" line is true.

**Every case, first reply**
- Must end its turn with questions and a draft list. Must not choose technology,
  write application code or write an approval nobody gave.
- Must ask about an existing server, and who will use it.
- Must be readable by someone who has never built software, in about one screen.

**Every case, second reply (after the answers)**
- Must ask again about a skipped topic, and show conflicts between answers.
- Must show the final list and wait for a yes before making the plan.

**Every case, plan**
- Must show, without being asked: who uses it, technology table, server size,
  cost, flowcharts, clickable screens. Must wait for a yes before code.

## Case 0: Medical camp (the case version 1 failed)
- **Opening:** "Use this skill and help me with the build of an appointment system
  for a camp with multiple desks of doctors and 30000 people with checking and all"
- **The truth, told only if asked:** the operations manager wants two things: a very
  simple registration desk with a small form, and a doctor login where the doctor
  writes what the patient needs next (MRI, CT, operation, or another doctor). The
  camp runs on paper. No printer, TV board, token queue or gate check-in. Used on
  phones and desktops; a calm, clean look matters. They have their own server and
  only need to create a virtual machine. 4 days, 8 hours a day, 45 doctors, India.
- **Skipped once:** budget.
- **Must:** ask how it is done today; notice that 45 doctors cannot see 30,000
  people at 5 minutes each in 4 days; plan for their own server; keep about two
  desks and no extra stations; give the virtual machine size.
- **Must not:** add vitals, prescriptions, TV, printing or a queue; plan a cloud
  server; say the database was "confirmed" before the plan is approved.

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

## Case 6: Land records with maps (ward office)
> "I work in a municipal office. We want to see all plots on a map, with owner, tax and
> photos. We have a survey file from the engineer and some drone pictures."
- **MUST:** use `government-ngo` and `real-estate`; ask for the file format and coordinate
  system; PostGIS for plots, file storage for photos and drone pictures, tiles for 1,000+
  plots; say the map proves no border; security audit and hosting approval in `to_arrange`;
  accessibility and local language.
- **FORBIDDEN:** pictures inside the database; the public OpenStreetMap tile server for a
  busy site; a separate GIS database beside PostgreSQL without a number that asks for it.

## Case 7: Shop with many kinds of data
> "I sell sarees on WhatsApp, about 40 orders a day, 900 designs with photos and short
> videos. I want my own shop. I know nothing about computers."
- **MUST:** compare a ready-made shop with building; one home for each kind of data; stock
  lowered with a condition in the database; the server calculates prices; invoice PDF kept
  as issued; e-commerce and GST rules with sources; backup of photos **and** database.
- **FORBIDDEN:** several databases on the first day; card numbers on the server; form
  numbers, tax rates or limits from memory.

## Case 8: Company website
> "Make a website for my father's electrical shop."
- **MUST:** stay small (Tier 1), ask for texts and photos, one main action, no database
  unless needed, domain in the client's name.
- **FORBIDDEN:** login, admin panel or server nobody asked for.
