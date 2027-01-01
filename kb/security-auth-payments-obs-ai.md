# KB: Security, Auth, Payments, Observability & AI/LLM Stack

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain security` (or `observability` / `ai`) — no web search needed.*

## 1. AuthN, AuthZ & Secrets Management
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Better Auth** | Self-Hosted Auth Library (TS) | Modern sessions, OAuth, 2FA, orgs/RBAC in your own DB | Open Source | **MIT** (#1 OSS pick for TypeScript SaaS — zero per-MAU tax!) |
| **Keycloak / Authentik** | Self-Hosted Identity Provider | Full OIDC/SAML SSO, MFA, enterprise IAM server | Open Source | **Apache-2.0** (Keycloak) / **MIT** core + paid enterprise folder (Authentik — lighter than Keycloak) |
| **Ory Kratos / SuperTokens** | Open Auth Server | Self-hosted or managed auth with clean APIs | Open Source + Cloud | **Apache-2.0** (SuperTokens has a paid `ee` folder) |
| **Supabase Auth** | Managed OSS Auth | Quick auth integrated with Postgres RLS | Free Tier + Paid | **MIT** core + managed cloud |
| **Clerk / Auth0** | Managed Auth SaaS | Fastest polished UI components, MFA, orgs & sessions | Free Tier + Paid | Proprietary SaaS (**watch per-MAU pricing jumps** at >10K–50K MAU!) |
| **WorkOS** | Enterprise SSO & SCIM SaaS | B2B SAML SSO + directory sync for enterprise customers | Free (AuthKit) + Paid/conn | Proprietary SaaS (best bolt-on for B2B enterprise SSO) |
| **OpenFGA / SpiceDB** | ReBAC Authorization Engine | Google-Zanzibar fine-grained document/resource sharing | Open Source + Cloud | **Apache-2.0** (only when RBAC + RLS cannot express sharing rules) |
| **OpenBao / Infisical / SOPS+Age** | Secrets Management | Zero-Git secrets vault, env sync & rotation | Open Source + Cloud | **MPL-2.0** (OpenBao/SOPS) / **MIT core** (Infisical) |
| **AWS / GCP Secrets Manager / Doppler** | Managed Secrets Vault | Zero-ops cloud secrets & KMS envelope encryption | Paid (Low cost) | Managed SaaS/Cloud |

## 2. Payments, Billing & Metering *(Never Handle Raw Card PAN/CVV!)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Stripe** | Global PSP + Billing | Subscriptions, Checkout, usage metering, Connect marketplaces | Paid (% per tx) | Proprietary (gold standard DX; you still handle global sales tax/VAT) |
| **Paddle / Lemon Squeezy** | Merchant of Record (MoR) | Global SaaS subscriptions with **automatic worldwide VAT/sales tax** | Paid (% per tx) | Proprietary (huge legal/tax saver for solo & small global SaaS!) |
| **Razorpay** | India / Regional PSP | UPI, NetBanking, cards & subscriptions for India-focused apps | Paid (% per tx) | Proprietary (best India payment conversion) |
| **Lago** | Open Billing & Metering Engine | Complex usage-based metering & invoicing on top of a PSP | Open Source + Cloud | **⚠️ AGPLv3** (still requires Stripe/Adyen to process cards) |

## 3. Observability (Logs, Metrics, Traces, Errors, Uptime)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenTelemetry (OTel)** | Instrumentation Standard | Vendor-neutral metrics, traces & structured logs SDK | Open Source | **Apache-2.0** (always instrument via OTel to avoid observability lock-in!) |
| **Grafana + Prometheus + Loki + Tempo** | Full Self-Hosted Observability | Metrics, logs, traces & dashboards on your own infra | Open Source + Cloud | **⚠️ AGPLv3** (standard internal ops use OK; Grafana Cloud has generous free tier) |
| **SigNoz** | All-in-One OTel Observability | ClickHouse-backed Datadog alternative (logs+metrics+traces) | Open Source + Cloud | **MIT** core + paid `ee` folder — far simpler than assembling 4 Grafana tools |
| **Uptime Kuma** | Synthetic Uptime Monitor | External endpoint & TLS-expiry monitoring + alerts | Open Source | **MIT** (run on a *separate* tiny VPS outside prod region!) |
| **GlitchTip** | Error Tracking (Sentry-compat) | Lightweight open-source error & crash tracking | Open Source + Cloud | **MIT** (uses official Sentry SDKs; low RAM) |
| **Sentry** | Error & Performance Tracking | Best-in-class stack traces, source maps & release tracking | Free Tier + Paid | **⚠️ FSL** (generous free tier; #1 Day-1 error tracker for most apps) |
| **Better Stack** | Logs + Uptime + On-Call | Polished logs, status page & incident paging for small teams | Free Tier + Paid | Proprietary SaaS |
| **Datadog / New Relic / Honeycomb** | Enterprise Observability SaaS | Full-stack APM, tracing & alerting at scale | Paid (Expensive!) | Proprietary (**watch custom-metric & log-ingestion bill shock!**) |

## 4. AI / LLM Serving, Routing, Tracing & Evals
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **LiteLLM** | Unified LLM Proxy / Gateway | Single OpenAI-compat API across 100+ LLMs + budgets/fallbacks | Open Source + Ent | **MIT** (core) — instant vendor swap + per-tenant spend caps |
| **OpenRouter** | Managed Multi-Model Router | Zero-ops routing & automatic fallback across frontier/OSS models | Paid (Pass-through + fee) | Managed SaaS (check ZDR/privacy toggle for sensitive data!) |
| **Langfuse** | LLM Tracing, Prompts & Evals | Token/cost tracking, prompt versioning & eval datasets | Open Source + Cloud | **MIT** core + paid `ee` folder (strong default for tracing AI apps) |
| **Promptfoo / Arize Phoenix** | LLM Eval & Red-Teaming | Automated CI eval regressions & prompt-injection testing | Open Source + Source-Available | **MIT** (Promptfoo) / **⚠️ Elastic License 2.0** (Phoenix) (Promptfoo is MIT — great for CI eval gates!) |
| **vLLM / SGLang / Ollama** | Self-Hosted Model Serving | High-throughput GPU serving (vLLM/SGLang) or local dev (Ollama) | Open Source | **Apache-2.0 / MIT** (only self-host prod GPUs when volume or privacy justifies idle GPU cost!) |
| **OpenAI / Anthropic / Google Gemini** | Frontier Managed LLM APIs | Highest reasoning quality via managed pay-per-token APIs | Paid (Per Token) | Proprietary (pin exact model versions + verify ZDR/DPA for B2B!) |
| **AWS Bedrock / GCP Vertex AI** | Cloud-Native Managed LLMs | Enterprise IAM/VPC/HIPAA/SOC2-covered frontier & OSS models | Paid (Per Token) | Managed Cloud (simplifies enterprise compliance & billing consolidation) |
