# KB: Hosting, Compute, Containers, IaC & CI/CD

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain hosting` — no web search needed.*

## 1. Self-Hosted PaaS, Orchestrators & VPS Providers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Coolify** | Self-Hosted PaaS | Heroku/Vercel-like git-push deploys, SSL & DBs on your own VPS | Open Source + Cloud | **Apache-2.0** (#1 OSS PaaS for budget-conscious small teams) |
| **Dokploy** | Self-Hosted PaaS | Lightweight Docker/Compose PaaS with Traefik & backups | Open Source + Cloud | **Apache-2.0** core; paid parts have another licence (light alternative to Coolify) |
| **Kamal** | Zero-Downtime Docker Deploy | Direct SSH container deploys to any Linux VPS (no control plane) | Open Source | **MIT** (great simplicity; single-file config) |
| **Docker Compose** | Local + Single-Node Runtime | Day-0 local dev parity & simple single-VPS deployments | Open Source | **Apache-2.0** (mandatory for Day-0 local DX) |
| **k3s / HashiCorp Nomad** | Lightweight Cluster Orchestrator | Multi-node self-hosted container scheduling without full K8s bloat | Open Source (k3s) + Source-Available (Nomad) | **Apache-2.0** (k3s) / **⚠️ BSL** (Nomad) |
| **Hetzner Cloud / Bare Metal** | Low-Cost Cloud VPS | Best price-to-performance CPU/RAM & huge included bandwidth | Paid (Very Low) | EU/US/SG regions; unbeatable value for OSS self-hosting |
| **DigitalOcean / Vultr / Linode** | Developer Cloud VPS | Simple VPS, managed DBs & predictable monthly pricing | Paid (Low–Med) | Easy UI; predictable egress pricing vs hyperscalers |

## 2. Managed PaaS, Serverless & Cloud Containers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Railway / Render** | Managed PaaS | Fastest zero-ops full-stack + worker + managed DB deploys | Free/Trial + Paid | Proprietary SaaS (great Tier 1 MVP speed; watch scale cost) |
| **Fly.io** | Global Micro-VM PaaS | Running Docker containers close to users with scale-to-zero | Paid (Pay-per-sec) | Managed (great global latency; verify HA volumes carefully) |
| **Vercel / Netlify** | Frontend / Edge PaaS | Next.js / SSR / SSG frontend hosting with preview URLs | Free Tier + Paid | Proprietary SaaS (**watch bandwidth & function-duration overages!**) |
| **Cloudflare Pages / Workers** | Global Edge Serverless | Ultra-cheap, zero-cold-start edge APIs & static frontends | Generous Free + Paid | Proprietary (V8 isolate limits — not full Node/native binaries) |
| **Google Cloud Run** | Managed Serverless Containers | Auto-scaling Docker containers (0→N) with zero K8s ops | Generous Free + Paid | Managed GCP (#1 cloud-native container pick for Tier 1–2!) |
| **AWS ECS (Fargate)** | Managed Cloud Containers | Production AWS container fleet inside VPC without K8s pain | Paid | Managed AWS (pair w/ ALB + RDS + OIDC CI) |
| **AWS Lambda** | Serverless FaaS | Event-driven webhooks, cron, spiky bursts | Generous Free + Paid | Managed AWS (always pair w/ RDS Proxy/pooler for SQL DBs!) |
| **Azure Container Apps** | Managed Serverless Containers | KEDA queue-based autoscaling containers on Azure | Free Tier + Paid | Managed Azure |
| **EKS / GKE / AKS / DOKS** | Managed Kubernetes | Multi-team (>15 devs), complex fleets, strict compliance | Paid (+ Ops Cost) | **Avoid Tier 1–2** unless dedicated platform team exists |

## 3. Infrastructure as Code (IaC) & CI/CD Pipelines
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenTofu** | Declarative IaC | Truly open Terraform fork for cloud infra provisioning | Open Source | **MPL-2.0** (Linux Foundation — preferred permissive IaC over BSL Terraform) |
| **Terraform** | Declarative IaC | Widest provider ecosystem for cloud infrastructure | Source-Available + Cloud | **⚠️ BSL 1.1** (fine for internal infra; OpenTofu is drop-in OSS) |
| **Pulumi** | Code-First IaC (TS/Py/Go) | Provision cloud infra using real programming languages | Open Source + Cloud | **Apache-2.0** (great if team prefers TypeScript/Python over HCL) |
| **Ansible** | Configuration Management | Hardening/patching Linux VPS & bare-metal servers | Open Source | **GPLv3** |
| **GitHub Actions** | Managed CI/CD | Automated lint, test, OIDC cloud deploys, security scans | Free Tier + Paid | Proprietary SaaS (#1 default CI; always use OIDC, never static keys!) |
| **GitLab CI / Woodpecker CI / Gitea Actions** | Self-Hosted / OSS CI/CD | Private/self-hosted pipelines with full control | Open Source + Paid | **MIT / Apache-2.0** (Woodpecker/Gitea) |
| **ArgoCD / Flux** | Kubernetes GitOps | Declarative continuous delivery for Tier 3 K8s clusters | Open Source | **Apache-2.0** (K8s only) |
