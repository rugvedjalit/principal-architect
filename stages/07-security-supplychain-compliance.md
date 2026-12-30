# Stage 7: Security, Auth, Supply Chain, Privacy & Compliance

**Goal:** Bake security, supply-chain integrity, abuse protection, and legal
compliance boundaries into the system *before* code hits production—flagging
every item that requires legal counsel or external audit.

**Load:** [../references/security-auth-legal.md](../references/security-auth-legal.md).

---

## Step 7.1 — Authentication (AuthN) & Authorization (AuthZ)
- **AuthN:** Match to client type:
  - Browser Web App: `HttpOnly`, `Secure`, `SameSite=Lax/Strict` session cookies
    (or short-lived access token + rotating refresh token).
  - Mobile / Public API: OAuth2/OIDC + PKCE, scoped API keys (hashed at rest).
  - B2B Enterprise: SAML/OIDC SSO + MFA enforcement for admins.
  - Service-to-Service: Workload identity / short-lived OIDC / mTLS.
- **AuthZ:** Default **RBAC** (+ DB **Row-Level Security** for multi-tenant
  isolation); use **ABAC** or **ReBAC** only for complex attribute/document-sharing graphs.
- **Default Deny:** Every endpoint enforces AuthN + AuthZ + object ownership check
  (**prevent BOLA / IDOR**, the #1 API vulnerability).

## Step 7.2 — Secrets, Encryption & Production Access Hygiene
- **Zero Secrets in Git:** Managed secret store (Infisical/OpenBao/AWS Secrets
  Manager/Doppler) + `.env.example` template only.
- **Encryption:** TLS 1.3 in transit; AES-256 at rest; KMS envelope encryption
  + field-level encryption for highly sensitive PII/tokens.
- **Rotation & Break-Glass:** Document secret rotation cadence, emergency
  revocation steps, and audited break-glass admin access (SSO + MFA + audit log).

## Step 7.3 — CI/CD Supply Chain & Application Hardening
- **Zero Long-Lived Cloud Keys in CI:** Authenticate CI/CD to cloud via **OIDC
  workload identity federation** with least-privilege deploy roles.
- **Supply-Chain Gates:** Lockfile enforcement, automated dependency CVE scan,
  container image scan, IaC security scan, **OSS license scan (block unapproved
  AGPL/SSPL)**, secret-scanning pre-commit/CI hook, and SBOM/artifact signing (Tier 2+).
- **Abuse & Edge Defense:** Per-IP + per-tenant rate limiting (strictest on
  login, signup, password reset, search, exports, AI endpoints), WAF/bot defense,
  strict CORS/CSP/security headers, SSRF egress allowlist for user-supplied URLs.

## Step 7.4 — Lightweight STRIDE Threat Model & Verification Tests
Build a concise threat table covering the top 6–10 concrete attack scenarios
(Spoofing, Tampering, Repudiation, Info Disclosure/Tenant Leak, DoS/Cost DoS,
Elevation of Privilege) + mandatory automated security tests:
- Cross-tenant BOLA/IDOR isolation test (Tenant A token cannot read/write Tenant B ID)
- Auth bypass & privilege escalation tests
- Webhook invalid-signature rejection & SSRF block tests

## Step 7.5 — Privacy, Legal & Compliance Applicability Matrix
- Map applicable regimes (GDPR, CCPA, PCI-DSS, HIPAA, SOC2, Data Residency).
- Maintain a **Sub-Processor List** (hosting, DB, auth, email, payments, logs,
  LLM provider), DPA/Privacy/ToS skeleton requirements, DSAR export/deletion SLA,
  and legal-hold rules.
- **Mandatory Disclaimer:** Clearly mark legal/regulatory interpretations
  **"Confirm with legal counsel / certified auditor before launch."**

## Exit Deliverable
- Draft `08-SECURITY-COMPLIANCE.md` using [../templates/08-security-compliance.md](../templates/08-security-compliance.md).
