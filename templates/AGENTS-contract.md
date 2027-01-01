# AGENTS.md — Locked System Architecture & Coding-Agent Build Contract

*(Optional for Claude Code: add a 1-line `CLAUDE.md` containing `See AGENTS.md` so all coding agents obey this identical contract.)*

- **Status:** `Draft (Stage 3)` | `Frozen (Stage 5)`
- **What the user approved:** `docs/project.json` (never change an approval or a quote; build only requirements marked `in`)
- **System Tier:** `Tier <1|2|3>` | **Architecture:** `<e.g., Modular Monolith + Worker, Vertical Slice>`
- **Source-of-Truth Docs:** `docs/03-ARCHITECTURE.md`, `docs/05-DATA-CONTRACT.md`, `docs/06-API-CONTRACT.md`, `docs/07-BUILD-PLAN.md`

---

## 1. Locked Technology Stack (Do Not Substitute Without ADR)
- **Runtime / Framework:** `<stack>`
- **Primary DB & Pooler:** `<e.g., PostgreSQL + PgBouncer>`
- **Object Storage:** `<e.g., Cloudflare R2 / S3>`
- **Cache / Queue:** `<e.g., Valkey / pg-boss>`
- **Auth / Payments / Email:** `<providers>`

*List every technology marked `in-use` in `docs/project.json`, and nothing that is not built.*

## 2. Repository Conventions & Module Boundaries
- Organize features as vertical slices under `src/modules/<domain>/`.
- External vendors MUST sit behind adapters in `src/adapters/<vendor>/` — never import vendor SDKs directly inside domain logic.
- Follow `docs/07-BUILD-PLAN.md` slice order strictly.

## 3. Contract-First Anti-Drift Rule (Mandatory)
- Machine-readable contracts (`openapi.yaml`, SQL migrations/DDL, event schemas, `.env.example`) are the ground truth.
- **Any code change altering an API, schema, event, env var, or boundary MUST update the corresponding contract and ADR in the same PR.**

## 4. Non-Negotiable Engineering Rules (Prevent Common AI-Coding Traps)
1. **No Ephemeral Disk Uploads:** Never save user files, avatars, or exports to local container disk; always use presigned uploads to Object Storage.
2. **Money & Time:** Store all timestamps in UTC (`TIMESTAMPTZ`); store all money as integer minor units + ISO-4217 currency code—never floats.
3. **Bounded Queries:** Every list endpoint MUST use cursor pagination (`max_limit ≤ 100`) and avoid N+1 queries.
4. **Concurrency & Idempotency:** Every mutating payment/inventory/webhook endpoint MUST require and enforce `Idempotency-Key` + atomic SQL/locking.
5. **Security & Isolation:** Enforce AuthN + AuthZ + tenant/object ownership check on every endpoint; verify webhook HMAC signatures; redact PII/tokens from logs; block private/metadata IPs on URL fetches (SSRF).
6. **Timeouts & Graceful Failure:** Every outbound HTTP/DB/LLM call MUST have an explicit timeout and bounded retry cap; cache failure MUST degrade gracefully (never crash app).
7. **Zero-Downtime Migrations:** Strictly Expand-and-Contract (N-1 compatible); never drop/rename live columns in one release.
8. **Dependency & License Gate:** Do NOT install new external packages/services without verifying permissive license (`MIT`/`Apache-2.0`/`BSD`/`ISC`) and logging in `docs/04-ADR-AND-LEDGER.md`.
9. **No Pretend Success:** Never report "sent", "saved" or "synced" unless it happened. Refused actions stay visible and are not lost.
10. **No Default Passwords:** Not in code, screens or compose fallbacks. First administrator comes from a one-time setup.
11. **Zero Prod Credentials:** Never read, store, or request production secrets; all prod deploys flow via CI/CD OIDC only.

## 5. Human-Approval Zones (Pause and Ask Before Modifying)
Coding agents MUST request explicit human sign-off before changing:
- Destructive database migrations or RLS/multi-tenancy isolation rules
- Payment, billing, refund, or ledger calculations
- Authentication, RBAC, encryption/KMS, or secrets configuration
- Production IaC, firewall/VPC rules, or spend-cap / kill-switch settings

## 6. Environment Variables Inventory (Must Match `.env.example`)
- `DATABASE_URL` | `OBJECT_STORAGE_BUCKET` | `AUTH_SECRET` | `<add all required keys>`

## 7. Required Verification Before Marking Any Task Done
- `make dev` / `docker compose up` boots cleanly with seed data
- Lint, typecheck, unit tests, and real-DB integration tests pass
- `python3 <skill>/scripts/prove.py .` passes for the requirement ids you touched
- Cross-tenant BOLA security test passes (if multi-tenant)
- Zero secrets detected; contracts updated to match code
