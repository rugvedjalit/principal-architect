# 08 — Security, Supply Chain, Privacy & Compliance

> **Legal Notice:** Regulatory mappings below are engineering guidance only.
> **Confirm all compliance, DPA, and legal obligations with qualified legal counsel / certified auditor before launch.**

## 1. AuthN, AuthZ & Tenant Isolation
- **AuthN Mechanism:** `<Session Cookies / OIDC + PKCE / API Keys / Enterprise SSO>`
- **AuthZ Model:** `<RBAC + DB Row-Level Security (RLS) / ABAC / ReBAC>`
- **Admin Access:** Mandatory SSO + MFA + immutable audit log + time-boxed impersonation.
- **Automated Security Tests:** Cross-tenant BOLA/IDOR test, privilege escalation test, webhook HMAC rejection, SSRF private-IP block.

## 2. Secrets, Encryption & CI/CD Supply Chain
- **Secret Store:** `<Infisical / OpenBao / AWS Secrets Manager>` — zero secrets in Git.
- **Encryption:** TLS 1.3 in transit; AES-256 at rest; KMS envelope encryption for sensitive fields.
- **Rotation & Break-Glass:** Rotation cadence `<90d>`; break-glass account audited & MFA-locked.
- **CI/CD Supply Chain:** Cloud auth via **OIDC** (no static cloud keys), lockfile pinning, CVE/image/IaC/secret/OSS-license scans, SBOM/signing (`Tier 2+`).

## 3. Lightweight STRIDE Threat Model
| Threat (STRIDE) | Target Asset | Concrete Attack Vector | Mitigation & Control | Verification (`Verified`/`Unverified`) |
|---|---|---|---|---|
| **Spoofing** | Auth / Webhooks | Forged webhook or stolen session | HMAC + replay window; `HttpOnly` rotating sessions | `Unverified` |
| **Tampering** | Payments / Prices | Client modifies amount/quantity | Server-side price lookup + `Idempotency-Key` | `Unverified` |
| **Info Disclosure** | Multi-Tenant DB | BOLA/IDOR reading another tenant | RLS + server ownership check + cross-tenant test | `Unverified` |
| **Denial of Service** | Auth / AI / Uploads | Credential stuffing or token/egress drain | Rate limits + per-user quotas + presigned size cap | `Unverified` |
| **Elevation of Priv** | Admin Routes | Regular user calling admin API | Default-deny middleware + role tests | `Unverified` |

## 4. Compliance, Licensing & Sub-Processor Registry
- **Applicable Regimes:** `<GDPR / CCPA / PCI (offloaded to PSP) / HIPAA / None>` *(Confirm w/ counsel)*
- **OSS License Audit:** All dependencies permissive (`MIT`/`Apache-2.0`/`BSD`/`ISC`); flagged copyleft/source-available exceptions: `<None | list + client approval>`.
- **Sub-Processors:** `<Hosting>, <DB>, <Auth>, <Email>, <Payments>, <Observability>, <LLM>` — DPA links & residency verified before launch.
- **DSAR Path:** Export endpoint/job + deletion/anonymization propagation SLA `≤ 30 days`.
