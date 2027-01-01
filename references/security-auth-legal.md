# Security, Auth, Supply Chain, Licensing & Compliance Catalog

*Internal reference — surface ONLY matched threats, auth patterns & legal flags.*

---

## 1. AuthN & AuthZ Patterns

| Dimension | Type | Use When | Mandatory Safety Rules |
|---|---|---|---|
| **AuthN** | **Session Cookies** *(Default Web)* | Browser web apps / SaaS | `HttpOnly`, `Secure`, `SameSite=Lax/Strict`, CSRF protection, server-side revocation |
| **AuthN** | **OAuth2 / OIDC + PKCE (JWT)** | Mobile apps, SPAs, SSO | Short-lived access token (5–15m) + rotating refresh token w/ reuse detection |
| **AuthN** | **Scoped API Keys** | Developer / partner APIs | Prefix + high entropy, store **hash only** (SHA-256/Argon2), scoped permissions & expiry |
| **AuthN** | **Enterprise SSO (SAML/OIDC) + MFA** | B2B enterprise buyers & ALL internal admins | Mandatory MFA for admin/break-glass accounts |
| **AuthN** | **Workload Identity / mTLS** | CI→Cloud & Service→Service | Zero static long-lived cloud keys; short-lived OIDC tokens |
| **AuthZ** | **RBAC** *(Default)* | Standard user/admin/member roles | Enforce on server every request + object-level ownership check (anti-BOLA/IDOR) |
| **AuthZ** | **Row-Level Security (RLS)** | Multi-tenant shared PostgreSQL | Enforce `tenant_id = current_setting(...)` at DB layer + automated cross-tenant tests |
| **AuthZ** | **ABAC / ReBAC** | Complex policies or Google-Docs-style sharing | Only when RBAC+RLS cannot model sharing graphs cleanly |

---

## 2. Supply Chain, Production Access & Application Hardening
- **CI/CD Auth:** OIDC federation to cloud (GitHub Actions OIDC → AWS/GCP) — **zero static `AWS_SECRET_ACCESS_KEY` in CI**.
- **Pipeline Security Gates:** Lockfile enforcement, dependency CVE scan, container image scan, IaC scan, pre-commit & CI secret scanning, **OSS license check**, and SBOM + artifact signing (Tier 2+).
- **Secrets & KMS:** Managed vault (Infisical/OpenBao/AWS Secrets Manager); TLS 1.3 in transit; AES-256 at rest; KMS envelope/field encryption for sensitive PII; documented rotation cadence + audited break-glass procedure.
- **App Defenses:** Token-bucket/sliding-window rate limits (strictest on auth, reset, search, export, AI), strict input validation (Zod/Pydantic), CSP/HSTS/CORS headers, **SSRF egress block** (block RFC1918 + `169.254.169.254` metadata IP on any user-supplied URL fetch).

---

## 3. Billing & Monetization Guardrails
- **PCI-DSS Scope Minimization (P0):** NEVER handle raw card numbers/CVV on your servers. Use hosted Checkout / Elements (Stripe, Paddle/Lemon Squeezy as Merchant of Record for global tax, or Razorpay).
- **Lifecycle Essentials:** Idempotent webhook sync for subscription state, usage metering table (append-only), dunning & grace period for failed renewals, billing reconciliation cron, and failed-payment alerting.

---

## 4. OSS License Admission Gate (Avoid Legal Traps!)
| License Class | Examples | Admission Policy |
|---|---|---|
| **Permissive** *(Default OK)* | MIT, Apache-2.0, BSD-2/3, ISC, PostgreSQL | Approved; preserve `LICENSE`/`NOTICE` |
| **Weak Copyleft** | LGPL, MPL-2.0 | Approved for unmodified libraries; note file-level obligations |
| **Strong / Network Copyleft & Source-Available** | **GPL-3.0, AGPL-3.0, SSPL, BSL, Elastic** *(e.g., MinIO AGPL, MongoDB SSPL, Redis ≥7.4, Elasticsearch)* | **STOP — FLAG FOR CLIENT & LEGAL APPROVAL.** Prefer permissive equivalents (`Valkey`, `PostgreSQL`, `SeaweedFS`/`R2`, `OpenSearch`/`Meilisearch` [MIT]) unless explicitly cleared. |

---

## 5. Privacy, Compliance & Legal Handoff Checklist
- **Applicability Check:** Start with the rules table in the matching `industries/` file. Identify if DPDP (India), GDPR (EU residents), CCPA, PCI-DSS, HIPAA, SOC2, or Data Residency applies.
- **Required Artifacts:** Sub-processor registry (list every SaaS/cloud/LLM vendor), DPA/Privacy Policy/ToS skeletons, data retention + legal-hold rules, and **DSAR ("Export my data" + "Delete my data")** workflow.
- **Mandatory Legal Boundary:** Label all regulatory assessments **"Guidance only — confirm with legal counsel / certified auditor before launch."**
