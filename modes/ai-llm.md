# Triggered Mode: AI / LLM & ML Workloads

*Load whenever `references/signals.md` detects AI chat, RAG, summarization,
embeddings, agent loops, vision/audio AI, or self-hosted model inference.*
This mode injects mandatory gates across **Stages 1, 3, 5, 8, and 9**.

---

## 1. AI Workload Archetypes (Surface Only What Matches)

| Archetype | Use When | Primary Risks |
|---|---|---|
| **Direct Structured Inference** | Classification, extraction, drafting, single-turn generation | Latency spikes, malformed JSON, provider rate limits |
| **RAG (Retrieval-Augmented Gen)** | Answering over private/company docs or catalogs | Stale index, **cross-tenant ACL data leaks**, hallucinated citations |
| **Multi-Step Tool / Agent Loop** | AI invokes APIs, queries DBs, or triggers actions | Infinite token loops, prompt injection triggering destructive writes |
| **Async Batch AI Pipeline** | Bulk document ingestion, transcription, nightly enrichment | Queue backlog, cost spikes, partial batch failure |
| **Self-Hosted Model Serving** | Strict data privacy, high steady volume, custom fine-tunes | GPU idle cost, cold starts, VRAM OOM, ops burden |

---

## 2. Stage-by-Stage Mandatory Gates

### Stage 1 & 2 — Token Unit Economics (Never Fold Silently Into Infra!)
- Estimate **input tokens + output tokens per user action × monthly actions**.
- Model cost-per-query and gross margin at **1×, 10×, and 100×** usage.
- Define **hard per-user / per-tenant daily & monthly token quotas** and a
  global provider spend cap + kill switch.

### Stage 3 & 4 — Model Routing, RAG ACLs & Storage
- **Model Routing:** Default cheap/fast model for classification/routing; reserve
  frontier models for complex reasoning. Always **pin exact model versions**
  (never unpinned floating aliases in production).
- **Provider Abstraction:** Wrap LLM calls behind a thin adapter/gateway (e.g.,
  Open-Source `LiteLLM` or internal port) so fallback/exit takes hours, not weeks.
- **Vector Store Ladder:** Start with `pgvector` inside PostgreSQL (up to ~1–5M
  vectors with HNSW) before adding a separate vector DB (Qdrant/Weaviate/Pinecone).
- **RAG Security Rule (P0 Blocker):** Enforce **tenant & document-level ACL
  filtering BEFORE retrieval** (metadata filter inside the vector query), never
  by asking the LLM to "ignore unauthorized chunks." Define index freshness SLO.

### Stage 5 & 6 — Streaming, Semantic Caching & Resilience
- Use **SSE (Server-Sent Events)** for interactive text streaming (disable proxy
  buffering; set explicit idle & total timeouts).
- Add **exact-prompt or semantic cache** (with strict tenant-scoped keys!) for
  repeated queries to cut cost 30–60%.
- Configure **per-call timeout, bounded retry (max 1–2 on 429/5xx), circuit
  breaker, and secondary fallback model/provider**.

### Stage 7 — AI Security & Privacy
- **Prompt Injection Defense:** Separate system instructions from untrusted user
  or retrieved data; validate all tool arguments with strict JSON Schema.
- **Human-in-the-Loop Gate (P0):** Destructive or financial tool calls (delete,
  charge, send external email) require explicit human confirmation or strict
  policy bounds—never autonomous execution without approval.
- **PII Redaction & Retention:** Strip/mask PII before sending to external LLM
  APIs where required; confirm **zero-data-retention (ZDR)** enterprise terms
  with the LLM sub-processor and list them in the sub-processor registry.

### Stage 8 & 9 — Evals, Regression Gates & Observability
- Maintain a versioned **Golden Eval Dataset** (20–100 representative cases +
  adversarial prompt-injection cases). Run evals in CI before changing prompts
  or upgrading pinned model versions.
- Trace every LLM call (Open-Source `Langfuse` / OTel): model version, latency
  (TTFT + total), input/output tokens, estimated cost, cache hit, user/tenant ID.
- Alert on: token burn anomaly, fallback activation rate, refusal/error spike,
  and infinite-loop step cap hits (always set `max_steps` on agent loops!).
