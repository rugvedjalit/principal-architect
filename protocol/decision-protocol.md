# Decision Protocol (Gap-Filler Engine)

Every technical decision across Stages 1–10 follows this exact loop so choices
are **traceable, right-sized, cost-aware, and auditable**.

---

## 1. The 6-Step Gap-Filler Loop (Apply to Every Pillar)

1. **Detect Signals:** Check `references/signals.md` against the user's stated
   features, lifecycle/support workflows, abuse vectors, and constraints.
2. **Consult Catalog Silently:** Read only the matching `references/*.md` file.
   Never dump unused types onto the user.
3. **Separate Day-1 vs. Later:**
   - What **must** exist on Day 1 (e.g., Primary DB + Object Storage for uploads)?
   - What can safely start consolidated and split later (e.g., Postgres FTS →
     Meilisearch when corpus > 500K rows or p95 search > 150ms)?
4. **Compare All 3 Ecosystem Tiers (KB-First — Zero Web Search):**
   - Query `python3 $S/lookup_kb.py --domain <domain>` (or read the matching
     `kb/*.md` table) FIRST to get verified options, licenses, and gotchas
     without spending web-search tokens.
   - **Open-Source (Self-Hosted)** — zero lock-in, lowest infra cost at scale, highest ops burden.
   - **Managed Open-Source (Hybrid)** — standard engine/protocol, low ops, clean exit path.
   - **Paid / Proprietary SaaS** — fastest launch, lowest ops, highest vendor lock-in / scale bill.
   - Only search the internet if a vendor is missing from `kb/`, `lookup_kb.py`
     marks the facts or a price `OLD`, or the user requests live pricing.
5. **Declare Contextual #1 Best Pick:** Never claim a universal "best." Output
   *"Best pick for this project's budget, ops skill, and scale"* + runner-up +
   explicit reason runner-up was rejected. Search both by name: the *where, when
   and why* lines say when a tool fits and what it does worse than the others.
6. **Record it:** add the decision to `decisions` in `docs/project.json` (the
   user-facing choice) and a row in the Decision Ledger (`04-adr-and-ledger.md`,
   or the decisions section of `03-DESIGN.md` for Tier 1).

---

## 2. Mandatory Decision Ledger Schema

Every major choice (architecture, each datastore, API/transfer protocol, cache,
LB/network, auth, hosting, observability, DR posture, AI provider) MUST record:

| Field | Requirement |
|---|---|
| **ID & Domain** | e.g., `DEC-004 (Database — Primary)` |
| **Decision** | Exact type + recommended implementation |
| **Day-1 vs. Later** | `Day-1` or `Later (consolidated into X)` |
| **Trigger / Re-open Condition** | Exact numeric threshold that forces revisiting (e.g., `DB CPU > 65% sustained` or `> 100K active users`) |
| **3-Tier Comparison** | OSS Self-Hosted / Managed-OSS / Paid SaaS options evaluated |
| **Runner-Up & Why Not** | Second-best option and the concrete reason it lost |
| **Reversibility** | `Two-Way Door` (easy to swap) or `One-Way Door` (hard/expensive to change — **the user must agree; write which answer or plan approval confirms it**) |
| **Cost Impact** | Estimated monthly range + provenance (`Estimate` / `Verified quote` + date/region) |
| **Evidence / Confidence** | `Verified` (recorded by `prove.py`, or read on the official page on a stated date), `Assumed` (derived from intake), or `Unverified` (needs benchmark/drill before launch) |
| **Owner** | Named human role responsible (e.g., `Tech Lead`, `Client Ops`, `Builder`) |

---

## 3. Plain-English Translation Rules

When talking to a less-experienced builder, always translate engineering metrics
back into business consequences:
- **Instead of:** *"What is your RPO and RTO?"*
  **Ask:** *"If the server dies right now, how many minutes of recent data could you afford to lose, and how long can the app be down before customers leave?"*
- **Instead of:** *"Strong vs. eventual consistency?"*
  **Ask:** *"If someone updates a profile or places an order, is a 5-second delay acceptable for others to see it, or must it be instant everywhere (like money or seat inventory)?"*
- **Instead of:** *"What is your read/write ratio and egress budget?"*
  **Ask:** *"Do users mostly browse/read or upload/create? Will there be photos, PDFs, or videos, and roughly how big?"*

---

## 4. Handling Uncertainty & Assumptions

- Ask at most **7 questions at a time**, only those that change the result. The
  six topics in `project.py` (scope, scale, hosting, budget, operations, data)
  always need an answer.
- A skipped question is asked once more before you assume anything.
- Assumptions are listed for the user at the next stop, each with what changes if
  it is wrong.
- **Stop and confirm** before a **One-Way Door** (main database, where it runs,
  how customers' data is kept apart, legal duties, or a jump in cost). See
  [gates-and-changes.md](./gates-and-changes.md).
