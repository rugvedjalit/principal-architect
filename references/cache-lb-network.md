# Caching, Edge, Load Balancing, Scaling & Network Lifecycle Catalog

*Internal reference — surface ONLY matched roles, layers & triggers.*

---

## 1. Caching & Edge Scopes (4 Core Scopes + Specialized)

| Scope | Layer(s) | Day-1 / Later | Use For | Invalidation & Safety Rules |
|---|---|---|---|---|
| **Edge / Client** | Browser HTTP + CDN / Origin Shield | `Day-1` | Static assets (content-hashed), images, public pages | `immutable` for hashed files; `stale-while-revalidate` for public reads; **NEVER cache private/auth responses publicly** |
| **Proxy / Gateway** | Nginx / Caddy / Varnish micro-cache | `Later` | Hot public GET endpoints under spike (1–60s) | Respect `Vary: Accept-Encoding`; bypass on `Authorization`/`Cookie` |
| **Application Local** | In-Process LRU/LFU | `Day-1` (config) | Feature flags, config, tiny hot lookups (<1ms) | Strict max entries/MB + short TTL (10–60s); not shared across replicas |
| **Distributed / DB** | Valkey/Redis + DB Materialized Views | `Day-1` (≥2 replicas) / `Later` | Sessions, rate limits, hot DB reads, aggregates | Cache-Aside default; **TTL + random jitter**; **singleflight/lock** (anti-stampede); null-cache/Bloom filter (anti-penetration); **graceful bypass if cache dies** |
| **Semantic / AI** | Vector-keyed response cache | `Later` (AI Mode) | Repeated equivalent LLM prompts | Mandatory tenant-scoped key isolation + strict similarity threshold |

*Patterns:* **Cache-Aside** (default), **Write-Through** (strict read-after-write), **Write-Behind** (loss-tolerant counters only), **SWR / Refresh-Ahead** (zero cold-miss spikes).

---

## 2. Load Balancing & Traffic Routing (5 Core Roles + 6 Algorithms)

### Core Traffic Roles
| Role | Layer | Day-1 / Later | Trigger / Use Case |
|---|---|---|---|
| **Reverse Proxy** | L7 | `Day-1` (VPS) | TLS termination, HTTP/2-3, compression, routing on single host |
| **L7 Application LB (ALB) / API Gateway** | L7 | `Day-1` (≥2 replicas) | Multi-instance stateless routing, WS/SSE upgrades, WAF, per-tenant rate limits |
| **L4 Network LB (NLB)** | L4 (TCP/UDP) | `Later` / `Day-1` (non-HTTP) | Raw TCP/UDP (MQTT, gaming, VoIP, DBs), TLS passthrough, extreme PPS |
| **DB Proxy / Pooler** | DB Protocol | `Day-1` (serverless) / `Later` (>50 conns) | Connection multiplexing (PgBouncer/Supavisor) + Primary/Replica read-write split |
| **Global Edge (GSLB / Geo-DNS / Anycast)** | DNS / BGP L3 | `Later` (Tier 3) | Multi-region latency routing, regional failover, global edge DDoS absorption |

*(East–West Internal LB & Client-Side gRPC LB activate only in multi-service / Tier 3 architectures.)*

### Load Balancing Algorithms
| Algorithm | Default Use | Watch-Out |
|---|---|---|
| **Least Connections** *(Default mixed)* | Mixed fast/slow APIs, SSE, WebSockets, AI streaming | Preferred over Round Robin whenever request duration varies |
| **Power of Two Choices (P2C)** | Modern high-scale proxies (Envoy/HAProxy/Nginx) | Avoids herding without global lock overhead |
| **Round Robin / Weighted RR** | Uniform, fast, stateless REST APIs | Poor when heavy endpoints mix with light endpoints |
| **Least Response Time (EWMA)** | Heterogeneous hosts or catching partial slowdowns | Needs active latency telemetry |
| **Consistent Hashing** | Sharded caches, WebSocket rooms, local cache affinity | Use virtual nodes / bounded load to prevent hot-key overload |
| **IP / Cookie Sticky Sessions** | Legacy stateful apps ONLY | **Anti-pattern for modern APIs** — store sessions in Valkey/signed cookies instead |

---

## 3. Scaling Strategy & Auto-Scaling Checklist
- **Progression (AKF Scale Cube):** Vertical Scale-Up → Diagonal (right-sized node × replicas) → Horizontal Stateless Out (**X**) → Functional Worker/Service Split (**Y**) → Data Partitioning/Sharding (**Z**).
- **Auto-Scaling Signals:**
  - Stateless Web/API: CPU (>65%), Memory (>75%), or p95 latency / RPS.
  - Background Workers: **Queue Depth / Oldest Message Age** (never CPU alone!).
- **Cold-Start & Lag Control:** Account for 30–120s boot time; use scheduled pre-warming for predictable peaks; keep `min_instances ≥ 2` for Tier 2+ zero-downtime HA; enable **SIGTERM graceful connection draining** (up to 30s).
- **Availability Progression:** Single-AZ (Tier 1) → Multi-AZ (Tier 2, 99.9%) → Multi-Region Active–Passive / Active–Active (Tier 3, ≥99.95%).

---

## 4. Network Lifecycle, VPC, DNS & TLS Hygiene
- **Private-by-Default:** DBs, caches, queues, and internal admin services sit in **private subnets** (never `0.0.0.0/0`); operator access via PrivateLink / VPN (WireGuard/Tailscale) / audited bastion.
- **IPAM & Egress:** Plan non-overlapping VPC CIDRs (dev/staging/prod); use static NAT egress IPs only when partners require IP allowlisting (watch NAT Gateway per-GB fees—prefer VPC endpoints for S3/storage!).
- **TLS & DNS Lifecycle:** Automated ACME/managed TLS renewal + expiry alerts (21d & 7d); health-checked DNS failover; drop DNS TTL to 60s 24h before planned cutovers.
