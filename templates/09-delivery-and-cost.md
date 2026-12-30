# 09 — Platform, Delivery, Release Safety, Day-0 DX & FinOps

## 1. Hosting Topology & Client Ownership
- **Compute / DB / Storage Pick:** `<#1 Best Pick from Decision Ledger>`
- **Client Ownership Verification:** All cloud accounts, domains/DNS, email domain, Git org, secret vault, and IaC state bucket live inside the **client's organization**. **AI agents hold zero production credentials.**

## 2. Environment Parity & Day-0 Developer Experience
| Environment | Purpose | Data Policy | Deploy Trigger |
|---|---|---|---|
| **Local** | Day-0 dev (`docker compose up` + seed) | Synthetic seed data only | Local command (<5 min setup) |
| **Staging** | Prod-like pre-release verification | Anonymized/synthetic data | Merge to `main` (auto via CI OIDC) |
| **Production** | Live customer traffic | Encrypted real data + PITR | Tagged release / manual approval gate |

## 3. Release ↔ Data-Migration Safety & Feature Flags
- **Deploy Order:** (1) Expand migration (N-1 compatible) → (2) Rolling/Blue–Green deploy + `/readyz` check → (3) Smoke test → (4) Throttled backfill → (5) Contract migration in next release.
- **Rollback Policy:** Instant app rollback (<5 min) for stateless regressions; forward-fix for irreversible data transforms. Rehearsed on staging: `Unverified`.
- **Feature Flags:** Every flag has an **owner**, **kill-switch default**, and **expiry ≤ 90 days**.

## 4. Assurance & Verification Matrix
| Test Type | Tool / Scope | Target Threshold | Status (`Verified`/`Unverified`) |
|---|---|---|---|
| Unit + Real-DB Integration | CI on every PR | 100% critical paths | `Unverified` |
| Security (BOLA / Secret / License) | CI gate | Zero critical/high | `Unverified` |
| Peak & 2× Burst Load Test | Staging pre-launch | Meets Stage 2 p95 SLO | `Unverified` |
| Dependency-Down & Rollback Drill | Staging pre-launch | Graceful degrade + <5m rollback | `Unverified` |

## 5. Range-Based FinOps Model & Spend Guardrails
- **Pricing Region & Date:** `<region>`, `<YYYY-MM-DD>` | **Provenance:** `Estimate — validate provider quotes before launch`

| Line Item | Low ($/mo) | Expected ($/mo) | High / Burst ($/mo) | Notes |
|---|---|---|---|---|
| Compute (Prod + Staging) | `$<n>` | `$<n>` | `$<n>` | `<specs>` |
| Primary DB + Replicas + Backups/DR | `$<n>` | `$<n>` | `$<n>` | `<specs>` |
| Cache / Queue / Search | `$<n>` | `$<n>` | `$<n>` | `<specs>` |
| Object Storage + CDN + Egress/NAT/Cross-AZ | `$<n>` | `$<n>` | `$<n>` | `<GB/mo>` |
| Observability (Logs/Metrics/Errors) | `$<n>` | `$<n>` | `$<n>` | `<retention>` |
| Managed SaaS (Auth, Email, AI Tokens, Support) | `$<n>` | `$<n>` | `$<n>` | `<usage>` |
| **Total Monthly Range** | **`$<low>`** | **`$<exp>`** | **`$<high>`** | **3-Yr Est. TCO: `$<range>`** |

- **Top 3 Cost-Sensitivity Drivers:** 1. `<driver>` 2. `<driver>` 3. `<driver>`
- **Hard Controls:** Budget anomaly alerts at **50% / 80% / 100%** (`$<cap>/mo`), per-user quotas, and emergency kill switch for expensive/AI endpoints.
