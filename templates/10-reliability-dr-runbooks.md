# 10 — Observability, Overload Policy, DR Posture, FMEA & Runbooks

## 1. Telemetry & Alert Matrix (Every Alert Links to a Runbook)
- **Logs:** Structured JSON (`request_id`, `tenant_id`, `route`, `status`, `latency_ms`); PII/tokens redacted; TTL `<30d>`.
- **Metrics:** RED (API/workers) + USE (CPU/RAM/disk/DB pool/queue depth).
- **Alerts:** 5xx SLO burn-rate, external uptime check, DB disk >80%, DB pool >80%, backup/cron **Dead-Man's Switch**, TLS expiry (21d/7d), billing anomaly.

## 2. Overload & Dependency Criticality Policy
| Dependency | Criticality | Timeout / Retry Cap | Behavior When Down / Slow |
|---|---|---|---|
| Primary DB | `Critical` | `5s / 0 on writes` | Fail-closed; shed excess load with `503 Retry-After` |
| Distributed Cache | `Degradable` | `200ms / 0` | **Fail-open** to DB with rate limit / singleflight |
| Email / Webhooks | `Degradable` | `5s / 3 w/ jitter` | Queue + exponential backoff → DLQ |
| AI / External API | `Optional` / `Degradable` | `15s / 1 retry` | Circuit breaker → fallback model or graceful message |

## 3. Disaster Recovery (DR) Posture
- **Selected Posture:** `Backup & Restore` | `Pilot Light` | `Warm Standby` | `Active-Active`
- **Backup Isolation:** Automated encrypted snapshots + WAL/PITR in isolated immutable cross-account/region bucket.
- **KMS / Key Recovery:** `<documented key escrow / multi-region KMS key>`
- **Failover & Failback:** DNS TTL `<60s>`, split-brain fencing `<old primary fenced/revoked>`, estimated DR monthly cost `$<n>`.
- **Last Measured Restore Drill:** `<Date or PENDING — must run before Go>` (`RPO: <val>`, `RTO: <val>`, Status: `Unverified` → `Verified`).

## 4. Unified Failure Mode & Effects Analysis (FMEA — Feeds PRR Gate)
| # | Failure Mode | Blast Radius | Detection Signal | Automatic Mitigation | Recovery Runbook | Severity (`P0`/`P1`/`P2`) |
|---|---|---|---|---|---|---|
| 1 | Primary DB slow / pool exhausted | All writes/reads | Pool >80%, p95 spike | Pooler + load shedding (`503`) | RB-01 | `P0` |
| 2 | Cache (Valkey) outage | Higher DB latency | Cache error alert | Graceful fail-open bypass | RB-02 | `P1` |
| 3 | Bad deploy / migration lock | Error spike / downtime | 5xx burn-rate alert | Instant rollback (<5m) + `lock_timeout` | RB-03 | `P0` |
| 4 | Queue backlog / DLQ flood | Delayed async jobs | Queue age alert | Worker autoscale + DLQ replay | RB-04 | `P1` |
| 5 | Secret leak / cost runaway | Security / bill shock | Billing / secret alert | Rotate secret + engage kill switch | RB-05 | `P0` |

## 5. Top-5 Incident Runbooks & RACI
- **RACI:** Primary On-Call: `<role>` | Escalation: `<role>` | Deploy/Rollback Authority: `<role>` | Cost Owner: `<role>`.
- **RB-01 (DB / Pool Exhaustion):** Check active locks (`pg_stat_activity`), terminate runaway queries, verify pooler health, scale vertically or promote replica if primary dead.
- **RB-02 (Cache Outage):** Confirm bypass active, monitor DB CPU, restart/replace cache node, warm hot keys gradually.
- **RB-03 (Bad Release Rollback):** Trigger CI rollback to previous immutable image tag, verify `/readyz` & 5xx drop, inspect logs before forward-fix.
- **RB-04 (Queue / DLQ Spike):** Pause noisy producer/flag, inspect DLQ error payload, fix handler bug, replay DLQ idempotently.
- **RB-05 (Secret Leak / Cost Spike):** Revoke & rotate compromised key in vault, trigger emergency feature/AI kill switch, audit access logs, notify client lead.
