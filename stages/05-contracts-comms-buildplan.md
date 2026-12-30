# Stage 5: Contracts, Communication, Data Transfer & Build Plan

**Goal:** Lock machine-readable API/event contracts, transfer & email hygiene,
third-party dependency isolation, produce a sequenced vertical-slice
**`BUILD-PLAN.md`**, and **freeze `AGENTS.md`** before implementation begins.

**Load:** [../references/comms-transfer-email.md](../references/comms-transfer-email.md).

---

## Step 5.1 — Select Communication & Transfer Protocols (Only What Applies)
- **Synchronous:** REST/JSON *(default)*, tRPC (TS monorepo), GraphQL (complex
  multi-client graphs + depth limits + DataLoader), gRPC (high-RPS internal).
- **Real-Time / Push:** SSE *(default for 1-way & AI streaming)*, WebSockets
  (bi-directional chat/collab + Redis pub/sub fan-out), WebRTC (P2P media),
  MQTT (IoT).
- **Asynchronous:** DB-backed queue (small scale) → Redis/Valkey queue or
  Managed Queue (SQS/Cloud Tasks) → Durable Workflows/Sagas (multi-step long
  processes) → Event Streams (Kafka/Redpanda/NATS only when volume/replay demands).

## Step 5.2 — Data Transfer Hygiene & Egress Protection
Enforce every rule that prevents production crashes and surprise bills:
- **Large Files:** Direct **Presigned Uploads** (+ multipart/resumable for >10MB)
  straight to Object Storage—never stream large binaries through app RAM.
- **Pagination & Bounds:** Cursor/keyset pagination on all list endpoints + hard
  `max_limit` (e.g., 100) + strict request body size limits.
- **Compression & Serialization:** Enable `Brotli`/`gzip` on HTTP; use binary
  serialization (Protobuf/Parquet) only where measured bandwidth/CPU justifies it.
- **Idempotency & Retries:** Require `Idempotency-Key` header on all non-idempotent
  POST/payment mutations; bounded retries with exponential backoff + jitter + DLQ.
- **Webhooks:** Inbound: verify HMAC signature + timestamp replay window + return
  `2xx` fast after enqueueing. Outbound: sign payloads, enforce timeouts, DLQ.

## Step 5.3 — Transactional Email Deliverability (If App Sends Emails)
Never reduce email to "just add SPF/DKIM":
- Pick provider (OSS relay / Amazon SES / Resend / Postmark — no raw VPS SMTP).
- Configure **SPF + DKIM + DMARC** (`p=quarantine`/`reject`), custom tracking
  domain, **suppression list** (bounces/complaints), and IP/domain warm-up plan.

## Step 5.4 — Third-Party Dependency & Billing Ledger
- List every external SaaS/API (Payments, Auth, Email, Maps, SMS, LLMs):
  wrap behind an internal **Adapter/Port**, assign explicit **timeout + retry
  budget + circuit breaker + fallback**, and record **Lock-In Score + Exit Plan**.
- If monetized: route payments through PSP (Stripe/Paddle/Razorpay), handle
  webhooks idempotently, plan usage metering, dunning/failed-payment retries,
  and subscription state sync.

## Step 5.5 — Machine-Readable Contracts, `BUILD-PLAN.md` & `AGENTS.md` Freeze
1. Draft concrete **API/Event Contract** (`06-API-CONTRACT.md` + OpenAPI/JSON schemas).
2. Create sequenced **`07-BUILD-PLAN.md`** ([../templates/07-build-plan.md](../templates/07-build-plan.md)):
   vertical slices in dependency order, acceptance criteria per slice, exact
   **"First 3 Agent Tasks"**, and Definition of Done.
3. **Freeze `AGENTS.md`** with locked contracts, `.env.example` inventory,
   forbidden zones, and anti-drift rule (*contract & code update in same PR*).

## Exit Deliverable
- `06-API-CONTRACT.md`, `07-BUILD-PLAN.md`, frozen `AGENTS.md`, updated Decision Ledger.
