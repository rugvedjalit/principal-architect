# Stage 1: Product Discovery, Scope & Signal Detection

**Goal:** Capture genuine business requirements, detect hidden operational and
technical workloads, and choose Greenfield vs. Brownfield mode—**before naming
any technology.**

**Load:** [../references/signals.md](../references/signals.md) (mandatory).
If an existing codebase is detected, also load [../modes/brownfield.md](../modes/brownfield.md).
If AI/LLM signals appear, also load [../modes/ai-llm.md](../modes/ai-llm.md).

---

## Step 1.1 — Mode Check (Greenfield vs. Brownfield)
- Inspect the workspace first. If source code, schemas, or deployment configs
  exist, switch to **Brownfield Mode** and complete the Stage-0 Evidence Audit
  before proposing changes.

## Step 1.2 — Plain-English Intake (Budget: ≤10 Blocking Questions)
Never quiz a non-expert user with architecture jargon. Ask only what is not
already clear from their prompt or repo:

1. **Product & Users:** What does the product do, who uses it (consumers, B2B
   teams, internal staff), and what are the top 3–5 core user journeys?
2. **Scale Horizon:** Expected active users at launch vs. 12 months? Any known
   burst events (product launches, 9 AM spikes, flash sales)?
3. **Data & Files:** Will users upload images, PDFs, videos, or bulk CSVs? Does
   the app need search, maps/location, analytics dashboards, or AI features?
4. **Freshness & Accuracy:** Which actions involve money, inventory, bookings,
   or strict accuracy (zero double-charging/overselling) vs. slightly stale data?
5. **Downtime & Data-Loss Pain:** If the app goes down for 1 hour or loses 15
   minutes of recent writes, is that an inconvenience or a business emergency?
6. **Monetization:** Free, subscriptions, usage-based billing, marketplace
   payouts, or one-time payments?
7. **Users' Geography & Compliance:** Single country or global? Handling EU
   personal data (GDPR), health records (HIPAA), payments (PCI), or enterprise
   B2B security questionnaires?
8. **Team & Ops Comfort:** How many developers will build/maintain it, and how
   comfortable are they managing Linux/Docker servers vs. managed services?
9. **Budget & Licensing Posture:** Rough monthly infrastructure budget ceiling?
   Preference for Open-Source self-hosted, Managed Open-Source, or Paid SaaS?
10. **Non-Goals & Timeline:** Target launch date and features explicitly *out*
    of v1 scope?

*Rule:* If the user wants fast defaults, fill unanswered items with conservative
`[Assumed]` entries and list them prominently for quick approval.

## Step 1.3 — Run the Master Signal Detector (Gap-Filler Scan)
Scan the user's answers against **every section** of `references/signals.md`:
- **Product Features** (uploads, search, real-time, offline, geo, AI, analytics)
- **Lifecycle & Support Workloads** (bulk imports/exports, notifications/email,
  billing/dunning/reconciliation, DSAR account deletion, tenant offboarding,
  admin support/impersonation)
- **Abuse & Legal Signals** (public signup/bot abuse, expensive endpoints, PII,
  regulated verticals)

Surface **only matched signals** back to the user in plain English:
*"Based on what you described, your system actually includes these X hidden
engineering workloads that we must plan for..."*

## Exit Deliverable
- Draft `01-DISCOVERY-BRIEF.md` using [../templates/01-discovery-brief.md](../templates/01-discovery-brief.md).
- Confirm all detected signals and `[Assumed]` items before Stage 2.
