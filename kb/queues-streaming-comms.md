# KB: Queues, Event Streaming, Workflows, Real-Time & Email

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain comms` — no web search needed.*

## 1. Background Job Queues & Message Brokers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **pg-boss / River / Graphile Worker** | Postgres-Backed Job Queue | Day-1 async jobs (emails, PDFs, webhooks) w/ zero extra infra | Open Source | **MIT / MPL-2.0** (transactional enqueue with DB writes! Great up to ~500 jobs/s) |
| **BullMQ** | Redis/Valkey Job Queue (Node) | Fast retries, delayed jobs, rate-limited workers in Node/TS | Open Source + Paid Pro | **MIT** (works with Valkey; pair with DLQ monitoring) |
| **Celery / Dramatiq / Sidekiq** | App Worker Queues (Py/Ruby) | Background processing in Python / Ruby stacks | Open Source + Paid Pro | **BSD / LGPL** (keep payloads small — pass IDs, not blobs!) |
| **RabbitMQ** | AMQP Message Broker | Complex routing, topic exchanges, dead-lettering, work queues | Open Source + CloudAMQP | **MPL-2.0** (reliable broker; not for infinite log replay) |
| **Amazon SQS** | Managed Queue Service | Zero-ops durable queues, FIFO, native DLQ, scale-to-zero | Free Tier + Paid | Proprietary AWS (ultra-cheap & rock-solid; 256KB payload cap) |
| **Google Cloud Tasks / Azure Service Bus** | Managed Queue Service | HTTP-push scheduled/retried jobs & enterprise messaging | Paid | Managed GCP / Azure |
| **Upstash QStash** | Serverless HTTP Queue | Serverless/edge webhook retries & cron without worker servers | Free Tier + Paid | Proprietary SaaS (great for Vercel/Workers apps) |

## 2. Event Streaming & Pub/Sub Platforms
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **NATS JetStream** | Lightweight Pub/Sub + Stream | Low-latency pub/sub, edge messaging & durable streams (Go) | Open Source + Synadia | **Apache-2.0** (tiny footprint vs Kafka; easy to operate!) |
| **Apache Kafka** | Distributed Commit Log | High-throughput (>5K msg/s) replayable event pipelines, CDC | Open Source + Confluent/MSK | **Apache-2.0** (heavy ops; **avoid Day-1** unless volume/replay proven) |
| **Redpanda** | Kafka-Compat Event Stream | High-performance C++ Kafka replacement without JVM/ZK | Source-Available + Cloud | **⚠️ Redpanda Community Edition License** (not open source; the old public repo is archived). Prefer Apache Kafka or NATS for new work unless you accept its terms |
| **Apache Pulsar** | Multi-Tenant Pub/Sub + Stream | Combined queuing + streaming with tiered storage | Open Source + Managed | **Apache-2.0** (complex architecture; Tier 3 only) |
| **AWS Kinesis / Google Pub/Sub** | Managed Cloud Streaming | Serverless managed event ingestion & fan-out | Paid | Proprietary Cloud (zero broker ops) |

## 3. Durable Workflows & Saga Orchestration
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Temporal** | Durable Execution Engine | Multi-day workflows, Sagas, reliable payment/AI pipelines | Open Source + Paid Cloud | **MIT** (gold standard for complex durable workflows; medium self-host ops) |
| **Restate** | Lightweight Durable Execution | Low-ops durable functions, state machines & sagas (Rust) | Source-Available + Cloud | **⚠️ BSL 1.1** |
| **Trigger.dev / Inngest** | Dev-Friendly Async Workflows | Serverless long-running jobs, AI steps, retries & sleeps | Open Source + Paid Cloud | **Apache-2.0** (Trigger.dev) / **⚠️ SSPL** (Inngest server; becomes Apache-2.0 later) — great DX for TS teams |
| **AWS Step Functions** | Managed State Machine | Visual AWS-native workflow orchestration | Paid | Proprietary AWS (watch per-state-transition costs at high volume!) |

## 4. Real-Time (WebSockets / WebRTC / IoT MQTT)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Native SSE (HTTP)** | 1-Way Server Push | AI token streaming, notifications, live order status | Standard HTTP (Free) | Simplest & cheapest; disable proxy buffering! |
| **Centrifugo** | Real-Time Messaging Server | Scalable WebSockets/SSE fan-out decoupled from app language | Open Source + Pro | **Apache-2.0** (Go; handles hundreds of thousands of conns cleanly) |
| **Socket.IO / Soketi** | WebSocket Server (Node) | Chat, rooms, collaborative presence (pair w/ Valkey adapter) | Open Source | **MIT** (Socket.IO) / **⚠️ AGPL-3.0** (Soketi, little activity since 2025: prefer Socket.IO). (Always add Valkey pub/sub adapter before running ≥2 instances!) |
| **Ably / Pusher** | Managed Real-Time SaaS | Zero-ops pub/sub WebSockets & presence at global edge | Free Tier + Paid | Proprietary SaaS (fast launch; watch concurrent-connection pricing) |
| **LiveKit** | WebRTC Media Infra | Voice/video calls, screen share, real-time AI voice agents | Open Source + Paid Cloud | **Apache-2.0** (best modern OSS WebRTC stack) |
| **EMQX / Eclipse Mosquitto** | MQTT Broker | IoT device telemetry & low-bandwidth sensor pub/sub | Open Source (Mosquitto) + Source-Available (EMQX) | **EPL/EDL** (Mosquitto, small to medium) / **⚠️ BSL 1.1** (EMQX since 5.9, very large IoT) |

## 5. Transactional Email Relays *(Never Self-Host Raw VPS SMTP!)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Amazon SES** | Managed Email Relay | Ultra-cheap high-volume transactional email (about $0.16 per 1,000) | Paid (Cheapest) | Managed AWS (requires production-access request + bounce SNS handler) |
| **Postmark** | Transactional Email SaaS | Best-in-class inbox deliverability & fast OTP/receipts | Paid | Proprietary SaaS (strictly transactional; superb reputation) |
| **Resend** | Developer Email SaaS | Clean API, React Email DX, fast setup for startups | Free Tier (3K/mo) + Paid | Proprietary SaaS (built on SES; great DX) |
| **SendGrid / Mailgun / Brevo** | Transactional + Marketing | Mixed transactional & campaign email relays | Free/Trial + Paid | Proprietary SaaS (separate transactional & marketing subdomains!) |
| **Postal** | Self-Hosted Mail Server | Air-gapped / strict self-host email *(⚠️ expert ops only)* | Open Source | **MIT** (IP warm-up & spam-filter reputation are notoriously hard) |
