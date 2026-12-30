# Stage 3: System Architecture, Client Delivery & `AGENTS.md` Birth

**Goal:** Lock the macro topology, internal code boundaries, client/frontend
delivery architecture, evolution triggers, and create the **living `AGENTS.md`
skeleton** *before* any code or detailed schemas exist.

**Load:** [../references/architecture-and-client.md](../references/architecture-and-client.md).

---

## Step 3.1 — Select Macro Topology & Internal Structure
- Default to **Modular Monolith** (+ **Async Worker** if any task > 1–2s).
- Only deviate to Serverless, Macro-Services, Microservices, Event-Driven,
  Local-First, or Data Pipeline when a concrete Stage 1–2 signal proves it.
- Choose an **Internal Code Architecture** optimized for safe AI-agent edits:
  - **Vertical Slice Architecture** *(default for most apps — self-contained feature folders minimize cross-file regressions)*
  - **Hexagonal / Ports & Adapters** *(when complex domain rules or vendor swap isolation is critical)*
- Define explicit **bounded module boundaries** (no cross-module direct DB table joins without interface ownership).

## Step 3.2 — Client & Frontend Delivery Architecture
Match client rendering and delivery strictly to product requirements:
- **Web Rendering:** SSR (SEO + dynamic auth), SSG/ISR (marketing/docs/catalogs),
  CSR/SPA (authenticated heavy dashboards), or Hybrid/Islands.
- **Mobile / Desktop / API-only:** PWA vs. Cross-Platform Mobile vs. Native vs.
  Desktop vs. Headless API/SDK.
- **Cross-Cutting Client Rules:**
  - Store all timestamps in **UTC**; localize only at presentation layer.
  - Store money in **integer minor units** (cents/paise) + ISO-4217 currency code—never floats!
  - Define image optimization, bundle-size budget, offline/push requirements, and
    WCAG 2.1 AA accessibility baseline where user-facing.

## Step 3.3 — Stage 1 → Stage 2 → Stage 3 Scaling Roadmap
Define the exact evolution path with **numeric split triggers** (e.g., *"Extract
media/PDF worker when web p95 > 400ms or queue depth > 500; never pre-split"*).
Confirm any **One-Way Door** structural choice with the user.

## Step 3.4 — Create the Living `AGENTS.md` Skeleton (Critical!)
Using [../templates/AGENTS-contract.md](../templates/AGENTS-contract.md), create
the initial `AGENTS.md` draft in the client repo locking:
- Chosen architecture & folder/module layout
- Forbidden AI-coding traps (no ephemeral disk uploads, no float money, no bypassing module boundaries)
- Human-Approval Zones (auth, billing, destructive migrations, IaC, secrets)
- Contract-first anti-drift rule

*(Note: `AGENTS.md` will be **frozen** with concrete schemas/APIs/build order at Stage 5 and **re-verified** at Stage 10.)*

## Exit Deliverable
- Draft `03-ARCHITECTURE.md` (with Mermaid system context & container diagram)
  using [../templates/03-architecture.md](../templates/03-architecture.md).
- Draft `AGENTS.md` skeleton + update `04-adr-and-ledger.md`.
