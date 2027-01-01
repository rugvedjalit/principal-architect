# KB: Caching, In-Memory Data Grids, HTTP Proxy Cache & CDN

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain caching` — no web search needed.*

## 1. Popular In-Memory Key-Value Caches
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Valkey** | In-Memory Key-Value Store | Default drop-in Redis replacement: caching, sessions, rate limits, pub/sub | Open Source + Managed Cloud | **BSD-3** (Linux Foundation; AWS/GCP backed — default OSS pick) |
| **Redis** | In-Memory Key-Value Store | Caching, sessions, streams, real-time data | Open Source + Paid Cloud | **⚠️ RSALv2 / SSPLv1 / AGPLv3** (Redis 8); legal review needed for some orgs |
| **Memcached** | Distributed In-Memory Cache | Ultra-fast, simple multi-threaded object caching | Open Source | **BSD-3** (no persistence, no complex data types, zero drama) |
| **Garnet** *(Microsoft)* | In-Memory Key-Value Store | High-throughput, multi-threaded Redis-wire-compatible cache | Open Source | **MIT** (very permissive; .NET/Tsavorite storage engine) |
| **Dragonfly** | In-Memory Key-Value Store | Vertical-scale, high-throughput multi-threaded Redis replacement | Source-Available + Paid Cloud | **⚠️ BSL 1.1 / DSAL** (free internal prod; cannot resell as managed DB) |
| **KeyDB** | Multithreaded Key-Value Store | Multi-threaded Redis fork for high-concurrency caching | Open Source | **BSD-3** (slower community momentum post-Snap; prefer Valkey 8+) |
| **Aerospike** | Distributed Key-Value DB | Sub-ms real-time edge/ad-tech/fraud caching & hybrid RAM+NVMe | Open Source + Paid Enterprise | **⚠️ AGPLv3 (CE)** / Proprietary (EE for strong consistency/24×7) |
| **Upstash Redis** | Serverless Managed KV | Pay-per-request HTTP/REST serverless caching & rate limits | Free Tier + Paid Cloud | Managed SaaS (great for serverless/edge; watch high-RPS cost) |
| **Amazon ElastiCache** | Managed Cache Service | Managed Valkey / Redis / Memcached on AWS | Paid | Managed AWS (Valkey nodes ~20–30% cheaper than Redis on AWS) |
| **Google Cloud Memorystore** | Managed In-Memory Cache | Managed Valkey / Redis / Memcached on GCP | Paid | Managed GCP (VPC-private; low ops) |
| **Azure Managed Redis** | Managed In-Memory Cache | Managed Redis Enterprise caching on Azure | Paid | Managed Azure |

## 2. Local In-Process & Distributed In-Memory Data Grids (JVM / Go / Rust / Node)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Caffeine** | Local In-Memory Cache | Highest-hit-rate Java/JVM application caching (W-TinyLFU) | Open Source | **Apache-2.0** (single-instance RAM only; bound max size!) |
| **Ehcache** | Local / Distributed Cache | Java enterprise application caching (JCache / tiered) | Open Source + Commercial | **Apache-2.0** (core) / Commercial (Terracotta clustering) |
| **Hazelcast** | Distributed In-Memory Data Grid | Distributed caching, compute & real-time stream processing | Open Source + Paid Enterprise | **Apache-2.0** (core) / Commercial Enterprise |
| **Apache Ignite** | Distributed In-Memory Platform | Large-scale distributed caching, SQL & in-memory computing | Open Source | **Apache-2.0** (heavy ops; Tier 3 / JVM enterprise) |
| **Infinispan** | Distributed In-Memory Cache | Java/Quarkus distributed key-value caching & data grid | Open Source | **Apache-2.0** |
| **Apache Geode** | Distributed In-Memory Data Grid | Low-latency enterprise distributed data caching | Open Source | **Apache-2.0** (heavyweight; legacy/enterprise) |
| **Oracle Coherence** | Distributed In-Memory Data Grid | Mission-critical enterprise Java/Oracle caching | Commercial + Open Source edition | Proprietary (Enterprise) / **UPL-1.0** (Community Edition); sensible only for Java/Oracle estates |
| **Ristretto / Otter (Go)** | Local In-Memory Cache | High-concurrency Go in-process caching | Open Source | **Apache-2.0 / MIT** |
| **Moka (Rust)** | Local In-Memory Cache | Caffeine-inspired concurrent Rust in-process cache | Open Source | **MIT / Apache-2.0** |
| **lru-cache (Node/TS)** | Local In-Memory Cache | Fast bounded LRU caching inside Node.js/Bun services | Open Source | **BlueOak-1.0.0** (permissive; always set `max` & `ttl` to avoid OOM) |

## 3. HTTP Reverse Proxy Caches & CDNs (Edge Cache)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Varnish / Vinyl Cache** | HTTP Reverse Proxy Cache | Ultra-fast website & public API response caching (VCL) | Open Source + Commercial | **BSD-2**. The open-source project now continues as **Vinyl Cache** (old GitHub repo archived); the Varnish name is the commercial product. Check which one you install; TLS needs a front proxy |
| **Nginx Proxy Cache** | HTTP Reverse Proxy Cache | Micro-caching hot public GET endpoints & static files | Open Source + Paid Plus | **BSD-2** (already in stack for many VPS setups) |
| **Apache Traffic Server** | HTTP Reverse Proxy Cache | High-throughput edge/origin HTTP caching | Open Source | **Apache-2.0** |
| **Cloudflare CDN** | CDN / Edge Cache | Global static/API caching, DDoS, WAF, zero-egress pairing w/ R2 | Free Tier + Paid | Proprietary SaaS (best default free+paid tier for most apps) |
| **Amazon CloudFront** | CDN / Edge Cache | Global media, static files & AWS origin caching | Free Tier + Paid | Proprietary AWS (watch per-GB egress cost at scale) |
| **Fastly** | Programmable Edge CDN | Instant purge (<150ms), VCL/Wasm edge compute, high-traffic media | Paid | Proprietary SaaS (developer-loved; higher minimum spend) |
| **Bunny.net CDN** | Low-Cost Global CDN | Cost-optimized video, images & static file delivery | Paid (Very Low $/GB) | Proprietary (often 5–8× cheaper per GB than CloudFront) |
| **Google Cloud CDN** | CDN / Edge Cache | Edge caching integrated with GCP Load Balancing & GCS | Paid | Proprietary GCP |
| **Akamai** | Enterprise CDN / Edge | Massive global media & enterprise security/edge delivery | Paid Enterprise | Proprietary (Tier 3 enterprise contracts) |
