# 04 — Master Decision Ledger & Architecture Decision Records (ADRs)

## 1. Master Decision Ledger (Single Source of Truth)
| ID | Domain | Best Pick | Day-1 / Later | OSS Self-Hosted | Managed-OSS | Paid SaaS | Runner-Up & Why Not | Door (`1-Way`/`2-Way`) | Monthly Cost Range & Provenance | Evidence | Owner | Re-Open Trigger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `DEC-001` | Architecture | `<pick>` | `Day-1` | `<opt>` | `<opt>` | `<opt>` | `<runner-up: reason>` | `2-Way` | `$0` (Estimate, `<date>`) | `Assumed` | `<owner>` | `<numeric trigger>` |
| `DEC-002` | Primary DB | `<pick>` | `Day-1` | `<opt>` | `<opt>` | `<opt>` | `<runner-up: reason>` | `1-Way` | `$<low>-<high>` (`<region, date>`) | `Assumed` | `<owner>` | `<numeric trigger>` |

## 2. Detailed ADRs (Required for Every One-Way Door & Major Pick)

### ADR-001: `<Decision Title>`
- **Status:** `Proposed` | `Accepted` | `Superseded`
- **Door Type:** `One-Way Door` | `Two-Way Door`
- **Agreed by the user in:** `<id of the question about this exact topic, or plan>` *(leave "not yet" if they have not; never cite an answer about something else)*
- **Context & Workload Signal:** `<why this decision exists>`
- **Decision:** `<chosen option + license class>`
- **Alternatives Considered (OSS / Managed-OSS / Paid):**
  - `<Option A>`: `<pros/cons>`
  - `<Option B>`: `<pros/cons>`
- **Consequences & Failure Modes:** `<operational burden, limits>`
- **Exit / Migration Path:** `<how to swap later if cost/scale changes>`
- **Re-Open Condition:** `<exact metric or business change>`
