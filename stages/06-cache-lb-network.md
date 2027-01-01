# Stage 6: Caching, Edge, Load Balancing, Scaling & Network Lifecycle

**Goal:** Eliminate read latency and egress bottlenecks, route traffic safely
across instances and regions, plan autoscaling without lag surprises, and lock
down network/DNS/TLS hygiene.

**Load:** [../references/cache-lb-network.md](../references/cache-lb-network.md).

> **The plan is already approved.** Work out the details of the technology, server
> and screens in `project.json`; do not choose again. If something must change,
> follow "When a new fact arrives" in [gates-and-changes](../protocol/gates-and-changes.md).
>
> **Small project (Tier 1):** write only "When it grows" in `03-DESIGN.md` and "Server and start" in `08-SECURITY-AND-OPERATIONS.md`
> ([design](../templates/small-design.md), [security and operations](../templates/small-security-and-operations.md)).
> Needed: https, closed database ports and one reverse proxy. Skip: cache servers, load balancers, several regions.
> The "Exit Deliverable" files below are for Tier 2 and 3.

---

## Step 6.1 — Caching & Edge Delivery Strategy
Select only the cache scopes that genuinely earn their complexity:
- **Client / Browser + CDN / Edge:** Immutable content-hashed static assets
  (`Cache-Control: public, max-age=31536000, immutable`), image optimization,
  origin shield/CDN to slash origin egress costs. *Never cache authenticated/private
  responses in a shared CDN.*
- **In-Process LRU:** Tiny hot config/feature flags (bounded size, short TTL).
- **Distributed Cache (Valkey/Redis):** Shared sessions, rate limits, hot queries,
  locks—added Day-1 if running ≥2 app replicas or heavy hot reads; else triggered
  when DB read CPU > 60% or p95 read > 200ms.
- **Safety Invariants:**
  - **Cache is NEVER the source of truth.** App must degrade gracefully if cache dies.
  - Use **TTL + random jitter** (anti-synchronized expiry), **singleflight/lock**
    (anti-stampede), and explicit write-path invalidation or versioned keys.

## Step 6.2 — Load Balancing & Traffic Routing
Match load balancer role & algorithm to real traffic shape:
- **Roles:** Reverse Proxy (single VPS) → L7 ALB (HTTP/2, HTTP/3, WS/SSE, WAF)
  → L4 NLB (raw TCP/UDP/high-PPS) → DB Pooler/Proxy (PgBouncer/Supavisor) →
  GSLB/Geo-DNS + Anycast (multi-region only).
- **Algorithms:** Prefer **Least Connections** or **Power of Two Choices (P2C)**
  for mixed/streaming workloads; **Round Robin** only for uniform fast APIs;
  **Consistent Hashing** for stateful sharded caches. **Avoid sticky sessions**
  for standard web APIs (store sessions in Valkey/Redis or signed cookies).
- **Connection Draining:** Configure graceful shutdown (`SIGTERM` → stop new
  requests → drain in-flight up to 30s → exit cleanly).

## Step 6.3 — Scaling & Auto-Scaling Policy
- Follow **Vertical → Diagonal → Horizontal (X) → Functional Worker Split (Y) →
  Data Partitioning (Z)**.
- **Scaling Signals:**
  - Web APIs: scale on **CPU (65%), RAM (75%), or p95 latency/RPS**.
  - Background Workers: scale on **Queue Depth / oldest message age**, NOT CPU!
- **Cold-Start & Autoscaling Lag:** Account for container boot time (30–120s);
  use scheduled pre-warming for predictable spikes and keep `min_instances ≥ 1`
  (or `≥ 2` in Tier 2+) for latency-sensitive production paths.

## Step 6.4 — Network Lifecycle, DNS & TLS Hygiene
- **Private-by-Default:** Databases, caches, queues, and admin ports live in
  **private subnets / VPCs**—NEVER exposed to `0.0.0.0/0`. Use PrivateLink/VPC
  peering or WireGuard/Tailscale/bastion for operator access.
- **DNS & TLS:** Automated TLS issuance & renewal (ACME/managed certs) with
  expiry alerting at 21 & 7 days; low DNS TTL (60–300s) before planned cutovers;
  explicit CIDR/IPAM plan and NAT egress IP allowlists if partners require them.

## Exit Deliverable
- Document Traffic, Cache, LB, Scaling & Network topology in `03-ARCHITECTURE.md`
  (and/or `09-DELIVERY-AND-COST.md`) + update `04-adr-and-ledger.md`.
