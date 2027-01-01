# Stage 4: Data, Databases, Multi-Tenancy, Integrity & Lifecycle

**Goal:** Uncover every distinct data workload, pick the minimum set of right
database types (with OSS / Managed-OSS / Paid options), lock per-workflow data
integrity, multi-tenancy, zero-downtime migration rules, and data lifecycle.

**Load:** [../references/databases-and-storage.md](../references/databases-and-storage.md)
and [../references/hosting-oss-scorecard.md](../references/hosting-oss-scorecard.md).

> **The plan is already approved.** Work out the details of the technology, server
> and screens in `project.json`; do not choose again. If something must change,
> follow "When a new fact arrives" in [gates-and-changes](../protocol/gates-and-changes.md).
>
> **Small project (Tier 1):** write only "Data" and "Actions that must never go wrong" in `03-DESIGN.md`
> ([design](../templates/small-design.md), [security and operations](../templates/small-security-and-operations.md)).
> Needed: steps 4.1 and 4.3 to 4.5. Skip: multi-tenancy (unless several organisations share the system), ERD.
> The "Exit Deliverable" files below are for Tier 2 and 3.

---

## Step 4.1 — From the Approved Data Map to the Design
`data_map` was approved in step 2. For each line write the details, using
[../references/data-kinds.md](../references/data-kinds.md):
1. Tables, or folders and file names, with the facts kept about each file.
2. What happens on arrival: checks, sizes, conversion, text reading, virus scan.
3. Who may see it, and how a file is opened (private link that expires).
4. For each copy: outbox event, version check, allowed age, alarm, rebuild command,
   nightly comparison. Put the rebuild and the restore of database **and** files in
   `proofs`.
5. The number at which it gets its own database later.

A data need found only now is a new fact: change `data_map` and ask again.

## Step 4.2 — Multi-Tenancy Isolation Model (If B2B / Multi-Org)
This is a **One-Way Door**—confirm with the user:
- **Shared DB + `tenant_id` + Row-Level Security (RLS)** *(Default for most SaaS — lowest cost & easiest migrations)*
- **Schema-per-Tenant** *(Medium isolation; migration pain > 500 tenants)*
- **DB-per-Tenant** *(Enterprise/regulated whales only; highest cost & ops)*

## Step 4.3 — Per-Workflow Data Integrity Contract
For every critical state-mutating workflow (checkout, booking, balance transfer,
quota deduction, webhook handling), explicitly specify:
- **Consistency & Isolation Level** (Read Committed vs. Serializable)
- **Concurrency Control:** Optimistic locking (`version` column) vs. Pessimistic
  locking (`SELECT ... FOR UPDATE`) vs. Atomic SQL update (`WHERE stock >= qty`)
- **State Machine (FSM):** Explicit allowed state transitions (e.g., `pending → paid → fulfilled`)
- **Delivery Semantics:** Design for **At-Least-Once + Idempotent Consumer**
  (unique idempotency key constraint in DB) + **Transactional Outbox** when
  writing to DB and publishing an event/job atomically.

## Step 4.4 — 7-Step DB Scaling Ladder & Zero-Downtime Migrations
- Commit to the **7-Step DB Scaling Ladder** (Index/Query tuning → Connection
  Pooling [PgBouncer/Supavisor] → Caching → Vertical Scale → Read Replicas →
  Partitioning/Archival → Sharding/Distributed SQL).
- Mandate **Expand-and-Contract Migrations** with **N-1 App Compatibility**:
  never drop/rename columns in one deploy; throttle large backfills; lock-timeout
  all DDL; specify rollback-vs-forward-fix rules.

## Step 4.5 — Data Lifecycle, Archival, Backup/PITR & Privacy
- Define per-table **Retention & Archival Policy** (hot → warm/cold object store
  or partition drop so DB never grows unbounded).
- Define **Deletion & DSAR Propagation** (soft-delete vs. hard-delete vs.
  anonymization/crypto-shredding across primary DB, replicas, search, caches,
  and backups).
- Specify **Backup & PITR** matched to Stage 2 RPO (plus automated off-host
  encrypted storage).

## Exit Deliverable
- Draft `05-DATA-CONTRACT.md` (with Mermaid ERD & starter SQL DDL/constraints)
  using [../templates/05-data-contract.md](../templates/05-data-contract.md).
- Update `04-adr-and-ledger.md` for every datastore & tenancy decision.
