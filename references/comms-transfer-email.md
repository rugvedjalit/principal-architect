# Communication, Data Transfer & Email Deliverability Catalog

*Internal reference — surface ONLY matched protocols & patterns.*

---

## 1. Synchronous, Real-Time & Asynchronous Types (18 Types in 3 Families)

### Family A — Synchronous Request–Response
| Type | Day-1 / Later | Use When | Mandatory Guardrails |
|---|---|---|---|
| **REST (HTTP/JSON)** *(Default)* | `Day-1` | Public APIs, web/mobile CRUD, wide compatibility | OpenAPI spec, cursor pagination, versioning (`/v1`), `Idempotency-Key` |
| **tRPC / Typed RPC** | `Day-1` (TS monorepo) | Same team owns client + server in one TypeScript repo | Runtime Zod validation + per-procedure authZ |
| **GraphQL** | `Later` / `Day-1` (multi-client) | Web + iOS + Android needing varied nested graphs | Query depth & cost limits, persisted queries, DataLoader (anti-N+1) |
| **gRPC (HTTP/2 + Protobuf)** | `Later` | High-RPS internal service-to-service, polyglot RPC | Strict deadlines/timeouts, backward-compatible proto fields |
| **SOAP / XML-RPC** | `Day-1` (legacy only) | Mandatory banking, insurance, or gov integration | Isolate behind an internal adapter |

### Family B — Real-Time & Push
| Type | Day-1 / Later | Use When | Mandatory Guardrails |
|---|---|---|---|
| **Short Polling** | `Day-1` (low freq) | Status checks every 5–30s (zero socket complexity) | Backoff when tab hidden; respect rate limits |
| **Long Polling** | `Later` (fallback) | Corporate proxies blocking SSE/WebSockets | Strict server timeout (25–30s) |
| **SSE (Server-Sent Events)** *(Default 1-way)* | `Day-1` | AI token streaming, live feeds, order status | Disable proxy buffering (`X-Accel-Buffering: no`), `Last-Event-ID`, idle timeout |
| **WebSockets** | `Day-1` (2-way) | Live chat, multiplayer, collaborative editing | Valkey/Redis pub/sub fan-out for ≥2 replicas, heartbeats, auth re-check |
| **WebRTC** | `Day-1` (media) | Live audio/video calls, screen sharing | Managed SFU/TURN relay; never hand-roll media servers early |
| **MQTT / CoAP** | `Day-1` (IoT) | Low-bandwidth/unreliable IoT devices | QoS level policy, device cert auth, topic ACLs |

### Family C — Asynchronous & Decoupled Messaging
| Type | Day-1 / Later | Use When | Mandatory Guardrails |
|---|---|---|---|
| **Point-to-Point Job Queue** | `Day-1` (if jobs >1s) | Emails, PDFs, imports, webhooks, AI tasks | DB queue (`pg-boss`/River) or Valkey/SQS; idempotent workers, backoff+jitter, DLQ |
| **Pub/Sub Broker** | `Later` | 1 publisher → N decoupled consumers | Schema contracts, consumer-side deduplication |
| **Distributed Event Stream** | `Later` (>5K msg/s) | High-throughput ordered pipelines, multi-consumer replay | Partition key design, consumer lag alert, schema registry |
| **Webhooks (In & Out)** | `Day-1` (integrations) | Stripe/partner callbacks & customer webhooks | Inbound: HMAC verify + timestamp window + fast `2xx` + queue; Outbound: sign + retry + DLQ |
| **Scheduled / Cron Jobs** | `Day-1` (if periodic) | Billing renewals, cleanups, digests | Single-runner lock (no duplicate firing across replicas!) + Dead-Man's Switch alert |
| **Durable Workflows / Sagas** | `Later` / `Day-1` (long flows) | Multi-step, multi-day flows with compensation | Explicit compensating actions; persist step state |
| **Transactional Outbox / CDC** | `Day-1` (money/events) | Atomic DB write + reliable event publish | Poller or Debezium CDC + idempotent consumer |

---

### Rules for every queue, event and webhook

1. **Twice is normal.** Queues deliver at least once. "Exactly once" holds only inside
   one product, never to the outside world. Every message has an `id`; the receiver saves
   the id in the same transaction as the result and skips it the second time.
2. **Order is not free.** Most queues mix the order when there are several workers or
   retries. First try to not need it: send the full new state with a `version` number, and ignore
   older ones. If order matters (steps of one order, one machine), use one key for each
   order: Kafka partition key, SQS FIFO group, or a lock for each order in a database queue.
   Never one line for everything: one bad message then stops everybody.
3. **Too many messages.** Decide what happens before it happens: a maximum queue length,
   a maximum number of workers (never more than the database can serve), and then refuse
   new work with a clear "try again in a minute". Alarm on the **age of the oldest message**,
   not only on the count. Urgent work (OTP) has its own queue, away from bulk work.
4. **Changing a message.** Every message has `type` and `version`. Only add optional fields.
   Readers ignore fields they do not know. Never rename, remove or give a field a new
   meaning: create version 2, send both, move the readers, then stop version 1. Update
   readers first, then senders. Keep a sample of each version as an automatic test.
5. **Messages that always fail.** After about 5 tries with growing waits, move it to a
   "failed" list with the reason. A person can look, fix and send again. Alarm at the first one.
6. **Put a pointer, not the file**, in a message: id and place. Keep messages under about 100 KB.
7. **Keep time limits.** An OTP message older than 5 minutes is thrown away, not sent late.

Envelope for every event: `id, type, version, time, source, subject (the record), data`
(CloudEvents names, plus our own `version`). Request APIs are described in OpenAPI, events in AsyncAPI.

### Special protocols of an industry

Machines, hospitals, banks and big companies may force one: FHIR, DICOM, ISO 20022, Modbus,
OPC UA, LoRaWAN, OCPP, SFTP, EDI. Look up with `lookup_kb.py --domain protocols`. Then:
- Ask the partner for the written guide, sample files and a **test system** before planning
  dates. This often takes longer than the code: put it in `to_arrange`.
- One adapter for each partner translates to your own simple message. Save the raw message
  as received for a limited time, so a dispute or a bug can be replayed.
- Old machine protocols have no login: separate network and a gateway that only sends out.
- **Night files (SFTP):** write under a temporary name and rename; file name with date and
  number; totals in the last line; save the checksum so the same file is not read twice;
  alarm when the file does **not** come; answer with a list of refused rows.

---

## 2. Data Transfer, Payload & Egress Hygiene (Non-Negotiable)
- **Serialization:** JSON (default) + **Brotli/gzip compression** (cuts egress 60–80%); Protobuf/MessagePack for internal binary; Parquet/Arrow for analytics.
- **Large File Uploads:** **Presigned Direct Uploads** (+ multipart/resumable TUS for >10MB) straight to Object Storage (S3/R2). Enforce MIME/magic-byte check + max size + malware scan if public.
- **Pagination & Limits:** Cursor/keyset pagination on all list endpoints; enforce `max_page_size ≤ 100` and strict HTTP payload limit (e.g., 1MB JSON).
- **Egress Cost Traps:** Co-locate app + DB in the same region/AZ; put CDN in front of public media; prefer zero-egress object storage (e.g., R2) for media-heavy apps.

---

## 3. Transactional Email Deliverability (Not Just SPF/DKIM!)
- **Never self-host production SMTP** on a raw VPS for transactional mail (OTP, receipts, password resets) — IP reputation causes spam-folder failures.
- **Required Stack:** Managed relay (Amazon SES / Resend / Postmark) + **SPF + DKIM + DMARC** (`p=quarantine` → `p=reject`) + separate subdomain for transactional vs. marketing (`mail.` vs `news.`) + **bounce/complaint webhook suppression list** + volume warm-up schedule.

---

## 4. Third-Party Dependency Isolation
Every external API (Payments, Auth, Email, Maps, SMS, LLMs) MUST have:
1. Internal **Adapter/Port** wrapper (prevents SDK sprawl across codebase)
2. Explicit **connect + read timeout**, **retry budget** (max 2–3 w/ jitter), **circuit breaker**, and **degraded fallback**
3. **Lock-In Risk Score (Low/Med/High)** + documented exit/swap effort in Decision Ledger
