# 07 — Sequenced Build Plan (Vertical Slices)

*Delete the example slices that do not apply; every requirement marked `in` appears under "Covers" exactly as in `project.json`. Execute slices strictly in order. Never build horizontal layers disconnected from end-to-end tests. Every slice updates contracts + tests in the same PR.*

## 1. First 3 Coding-Agent Tasks (Start Here!)
1. **Task 1 (Day-0 Foundation):** Initialize repo layout, `docker-compose.yml` (DB + local deps), `.env.example`, lint/typecheck, CI pipeline skeleton, `/healthz` + `/readyz`.
2. **Task 2 (Schema & Tenant/Auth Core):** Apply initial SQL migrations, connection pooling, AuthN/AuthZ middleware, and automated cross-tenant BOLA isolation test.
3. **Task 3 (First End-to-End Vertical Slice):** Implement `<core journey #1>` from DB → service → API → UI/client + integration test + OpenAPI contract update.

## 2. Full Vertical Slice Sequence
| Slice | Covers | Scope | Depends On | Acceptance Criteria (Definition of Done) |
|---|---|---|---|---|
| **Slice 0** | — | Day-0 DX, CI, Health, Secrets/Env check | None | `docker compose up` boots clean; CI runs lint + test + secret scan |
| **Slice 1** | `<R-ids>` | First-use setup on an empty system, AuthN/AuthZ, Tenancy, Audit log | Slice 0 | First administrator created and logged in without sample data; login/session works; cross-tenant isolation test passes |
| **Slice 2** | `<R-ids>` | Core Domain Journey #1 | Slice 1 | End-to-end API + DB + idempotency + contract test green |
| **Slice 3** | `<R-ids>` | File Uploads / Search / Background Worker | Slice 2 | Presigned upload verified; async job retries + DLQ tested |
| **Slice 4** | `<R-ids>` | Billing / Webhooks / Email Deliverability | Slice 2 | Signed webhook test passes; failed-payment state handled |
| **Slice 5** | — | Observability, Rate Limits, Load & Restore Drill | Slices 1–4 | Structured logs (PII redacted), alerts wired, 2× load & restore verified |

## 3. Definition of Done (Every PR)
- [ ] Unit + real-DB integration tests pass
- [ ] Contracts (`openapi.yaml`, DDL, `.env.example`) updated in the same PR (zero drift)
- [ ] Zero new external dependencies without Decision Ledger & OSS license check
- [ ] Zero secrets or PII logged
