# 03 — System Architecture & Evolution Roadmap

- **Macro Topology:** `<e.g., Modular Monolith + Async Worker>`
- **Internal Structure:** `<e.g., Vertical Slice Architecture>`
- **Client Delivery:** `<e.g., SSR Web + Static CDN>`
- **Multi-Tenancy Model:** `<N/A | Shared DB + RLS | Schema | DB-per-Tenant>` *(hard to undo; agreed in `<question id or plan>`)*

## 1. System Context & Container Diagram
```mermaid
flowchart LR
    User["User / Browser / Mobile"] --> CDN["CDN / Edge Cache"]
    CDN --> LB["Reverse Proxy / L7 LB"]
    LB --> App["Modular Monolith API"]
    App --> DB["Primary DB (Private Subnet)"]
    App --> Obj["Object Storage (Presigned)"]
    App --> Queue["Job Queue"]
    Queue --> Worker["Background Worker"]
    Worker --> DB
```

## 2. Bounded Modules & Ownership
| Module / Component | Owns Data | Sync vs. Async | External Dependencies |
|---|---|---|---|
| `<e.g., auth>` | `users, sessions` | Sync | `<Auth provider>` |
| `<e.g., billing>` | `subscriptions, invoices` | Sync + Webhook Queue | `<Stripe/Paddle>` |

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
