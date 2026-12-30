# 06 — API, Communication, Data Transfer & Dependency Contract

## 1. Selected Protocols (Only What Applies)
- **Synchronous API:** `<REST JSON /v1 | tRPC | GraphQL | gRPC>`
- **Real-Time / Push:** `<None | SSE | WebSockets | WebRTC>`
- **Asynchronous Jobs / Events:** `<DB Queue | Valkey/BullMQ | SQS | Event Stream>`
- **Email Deliverability:** `<Managed Relay>` + `SPF/DKIM/DMARC` + suppression webhook + warm-up.

## 2. Standard API Conventions
- **Pagination:** Cursor/keyset (`?cursor=...&limit=20`, hard `max_limit=100`).
- **Payload & Compression:** Max JSON body `1MB`; `Brotli`/`gzip` enabled.
- **Idempotency:** Required `Idempotency-Key` header on all non-idempotent POST/billing mutations (24h retention).
- **Large Files:** Client requests presigned upload URL → uploads directly to Object Storage → notifies API on completion (magic-byte + max-size check).
- **Error Envelope (RFC 9457 Problem Details):** `{ "type", "title", "status", "detail", "request_id" }`.

## 3. Core Endpoints & Event Schemas
| Method / Event | Path / Topic | Auth / Role | Idempotent? | Rate Limit | Contract Ref |
|---|---|---|---|---|---|
| `GET` | `/healthz` & `/readyz` | Public (no secrets) | Yes | High | `openapi.yaml` |
| `POST` | `/v1/<resource>` | Auth + RBAC | `Idempotency-Key` | `<N/min>` | `openapi.yaml` |
| `EVENT` | `<domain.action.v1>` | Internal Queue | Consumer-dedup | — | `events.schema.json` |

## 4. Webhook Security (Inbound & Outbound)
- **Inbound:** Verify HMAC signature + timestamp replay window (≤5 min) → enqueue async → return `200 OK` within 2s.
- **Outbound:** Sign with rotating webhook secret, 5s timeout, exponential backoff + jitter (max 5 attempts) → DLQ.

## 5. Third-Party Dependency & Exit Ledger
| Vendor / Service | Purpose | Adapter Path | Timeout / Retry / Breaker | Lock-In Risk & Exit Plan |
|---|---|---|---|---|
| `<Stripe / Paddle>` | Payments / Billing | `src/adapters/billing/` | `10s / 2 retries / breaker` | `Medium — swap via BillingPort` |
| `<Resend / SES>` | Transactional Email | `src/adapters/email/` | `5s / 2 retries / queue` | `Low — SMTP/HTTP adapter` |
