# 03 — System Architecture & Evolution Roadmap

- **Macro Topology:** `<e.g., Modular Monolith + Async Worker>`
- **Internal Structure:** `<e.g., Vertical Slice Architecture>`
- **Client Delivery:** `<e.g., SSR Web + Static CDN>`
- **Multi-Tenancy Model:** `<N/A | Shared DB + RLS | Schema | DB-per-Tenant>` *(hard to undo; agreed in `<question id or plan>`)*

## 1. Parts, Components & Paths
See [00-ARCHITECTURE.md](./00-ARCHITECTURE.md), made from `architecture` in
`project.json`. Do not copy it here.

## 2. Rules Between Components
- **Who owns which data:** each table is written by one component only. `<exceptions and why>`
- **Who may call whom:** `<e.g., features never import each other; they go through payments and notices>`
- **Calls outside:** `<timeout, number of tries, what happens after the last one, for each outside service>`

## 3. Traffic, Cache, Load Balancing & Network Summary
- **Caching Layers Active Day-1:** `<Browser/CDN + In-Memory | Valkey>`
- **Load Balancer & Algorithm:** `<e.g., L7 ALB + Least Connections + 30s drain>`
- **Auto-Scaling Signals:** Web = `<CPU/p95>`; Workers = `<Queue depth>`
- **Network Isolation:** DB/Cache in private subnet; automated TLS renewal; DNS failover TTL `<Ns>`.

## 4. Phased Scaling Roadmap (Explicit Numeric Split Triggers)
| Stage | Topology Changes | Exact Trigger to Advance |
|---|---|---|
| **Stage 1 (Launch)** | `<Single/Dual container + Managed PG + R2>` | — |
| **Stage 2 (Growth)** | `<Add Valkey + Read Replica + Dedicated Worker>` | `DB CPU > 65%` OR `Queue depth > 500` OR `p95 > 250ms` |
| **Stage 3 (Scale)** | `<Multi-AZ/Region + Domain extraction + Partitioning>` | `Team > 15 devs` OR `Write ceiling / SLA ≥ 99.95%` |
