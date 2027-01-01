# KB: Load Balancers, API Gateways, DB Poolers & Networking

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain network` — no web search needed.*

## 1. L7 Reverse Proxies, Load Balancers & API Gateways
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Caddy** | L7 Reverse Proxy & LB | Easiest single-VPS reverse proxy w/ automatic HTTPS/ACME | Open Source | **Apache-2.0** (#1 default for VPS / small teams) |
| **Nginx** | L7/L4 Reverse Proxy & LB | High-performance web serving, proxy cache, routing | Open Source + Paid Plus | **BSD-2** (battle-tested everywhere; manual certbot or managed TLS) |
| **HAProxy** | L7/L4 High-Speed LB | Ultra-reliable L4/L7 balancing, health checks, Least-Conn/P2C | Open Source + Enterprise | **GPLv2 / LGPL** (gold standard for self-hosted LB clusters) |
| **Traefik** | Cloud-Native L7 Proxy | Auto-discovering Docker / Kubernetes ingress & TLS | Open Source + Enterprise | **MIT** (used by Coolify/Dokploy) |
| **Envoy** | Cloud-Native L7/L4 Proxy | High-scale gRPC, HTTP/3, service mesh, P2C load balancing | Open Source | **Apache-2.0** (CNCF standard; complex raw YAML—use via gateway) |
| **Kong Gateway / Apache APISIX** | Full API Gateway | Multi-tenant rate limiting, auth plugins, API analytics | Open Source + Paid Cloud | **Apache-2.0** (only add when simple reverse proxy isn't enough) |
| **AWS ALB** | Managed L7 Cloud LB | Path/host routing, TLS offload, WS/gRPC, WAF on AWS | Paid (~$18+/mo + LCU) | Managed AWS (zero ops; pair with ECS/EKS) |
| **GCP Cloud Load Balancing** | Managed Global L7/L4 LB | Single global Anycast IP across multiple regions on GCP | Paid | Managed GCP (best-in-class global routing) |
| **Azure Application Gateway** | Managed L7 LB + WAF | L7 routing & WAF for Azure workloads | Paid | Managed Azure |

## 2. L4 Transport Load Balancers & Global Edge (GSLB / Anycast)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **AWS NLB / GCP Passthrough NLB** | Managed L4 TCP/UDP LB | Millions of RPS, ultra-low latency, MQTT/gaming/TLS passthrough | Paid | Managed Cloud |
| **IPVS / LVS + Keepalived** | Linux Kernel L4 LB + VIP | High-speed bare-metal/VPS HA failover & L4 balancing | Open Source | **GPLv2** (Tier 2–3 self-hosted HA) |
| **Katran (Meta)** | XDP/eBPF L4 LB | Extreme packet-rate L4 load balancing | Open Source | **GPLv2** (Tier 3 hyperscale only) |
| **Cloudflare Load Balancing / Spectrum** | Global Anycast GSLB / L4 | Geo-steering, health-checked failover, DDoS absorption | Paid Add-On | Proprietary SaaS (pairs seamlessly with Cloudflare DNS/WAF) |
| **AWS Route 53** | Managed Geo-DNS / GSLB | Latency/geo routing & health-checked regional DNS failover | Paid (Low cost) | Managed AWS |

## 3. Database Load Balancers & Connection Poolers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PgBouncer** | Postgres Connection Pooler | Transaction-mode pooling for serverless or >50 app connections | Open Source | **ISC** (#1 default Postgres pooler; lightweight C) |
| **PgCat / Odyssey** | Postgres Pooler + Read/Write LB | Sharding, read-replica query splitting & multi-threaded pooling | Open Source | **MIT / BSD-3** (only with Postgres read replicas; PgCat has had little activity since early 2025, check before choosing) |
| **Supavisor** | Cloud-Native Postgres Pooler | Multi-tenant high-concurrency Postgres pooling (Elixir) | Open Source + Supabase | **Apache-2.0** |
| **ProxySQL** | MySQL Pooler & Query Router | Read/write splitting, connection multiplexing & caching for MySQL | Open Source + Paid | **GPLv3** |
| **AWS RDS Proxy** | Managed DB Pooler | Serverless Lambda → RDS Postgres/MySQL pooling & fast failover | Paid | Managed AWS (zero ops; costs per vCPU) |

## 4. Private Networking, VPN & Service Mesh
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **WireGuard / Tailscale** | Encrypted Mesh VPN | Zero-trust operator access to private DBs & internal admin tools | Open Source + Paid | **GPLv2 / BSD-3** (Tailscale's free plan is non-commercial only; far safer than exposing SSH/DB ports!) |
| **Cloudflare Tunnel** | Outbound Zero-Trust Tunnel | Expose origin apps with zero open inbound firewall ports | Free Tier + Paid | **Apache-2.0** (`cloudflared`) + Cloudflare edge |
| **Cilium / Istio / Linkerd** | K8s eBPF CNI / Service Mesh | mTLS, traffic shaping & East–West LB in large K8s clusters | Open Source | **Apache-2.0** (**Tier 3 K8s only** — never add early!) |
