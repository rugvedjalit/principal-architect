# 02 — Workload Profile, Capacity Model & Unit Economics

- **Assigned Project Tier:** `Tier 1 (MVP)` | `Tier 2 (Growth)` | `Tier 3 (Scale/Regulated)`
- **Pricing / Assumptions Date & Region:** `<YYYY-MM-DD>`, `<region>`
- **Evidence Status:** `Assumed` *(re-verify via load test before launch)*

## 1. Demand & Capacity Ranges (`scripts/capacity_estimator.py`)
| Metric | Low (Conservative) | Expected (Launch / 12m) | Burst (5×–10×) |
|---|---|---|---|
| Monthly Active Users (MAU) | `<n>` | `<n>` | `<n>` |
| Daily Active Users (DAU) | `<n>` | `<n>` | `<n>` |
| Requests / sec (RPS) | `<n>` | `<n>` | `<n>` |
| Read / Write Ratio | `<e.g., 85:15>` | `<e.g., 85:15>` | `<e.g., 85:15>` |
| Structured DB Storage (Yr 1 / Yr 3) | `<GB>` | `<GB>` | `<GB>` |
| Object / Media Storage (Yr 1 / Yr 3) | `<GB>` | `<GB>` | `<GB>` |
| Monthly Bandwidth / Egress | `<GB/mo>` | `<GB/mo>` | `<GB/mo>` |
| Estimated DB Connection Pool Need | `<n>` | `<n>` | `<n>` |

- **First Predicted Bottleneck at 10× Load:** `<e.g., DB read CPU / egress / LLM tokens>`

## 2. Server Size
| Server | vCPU | Memory | Disk | Runs on |
|---|---|---|---|---|
| Live | `<n>` | `<n> GB` | `<n> GB` | `<approved place>` |
| Test | `<n>` | `<n> GB` | `<n> GB` | `<place>` |

*Event or site: also paste the "Can the desks serve everyone?" table from `capacity_estimator.py`.*

## 3. Targets: SLO, Latency, RPO & RTO
| Target | Value | Evidence |
|---|---|---|
| Availability SLO | `<99.5% / 99.9% / 99.95%>` | `Assumed` |
| API Latency (p95 Read / p95 Write) | `<200ms / 400ms>` | `Assumed` |
| RPO (Max Acceptable Data Loss) | `<e.g., ≤ 5 min>` | `Assumed` |
| RTO (Max Acceptable Recovery Time) | `<e.g., ≤ 1 hour>` | `Assumed` |

## 4. Preliminary Unit Economics (Cost per 1,000 MAU)
| Scale | Est. Monthly Infra + AI Range | Cost / 1K MAU | Margin Risk |
|---|---|---|---|
| `1×` (Launch) | `$<low>–$<high>` | `$<val>` | `<Low/Med/High>` |
| `10×` (Growth) | `$<low>–$<high>` | `$<val>` | `<Low/Med/High>` |
| `100×` (Scale) | `$<low>–$<high>` | `$<val>` | `<Low/Med/High>` |

- **Primary Margin Killer to Guard:** `<e.g., uncached media egress / free-tier LLM abuse>`
