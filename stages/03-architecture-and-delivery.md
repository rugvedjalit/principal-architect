# Stage 3: Architecture & Plan Pack (Step 2, Plan)

**Goal:** decide the main parts, then show the whole plan simply enough that the
user can say yes or no.

**Load:** [../references/architecture-and-client.md](../references/architecture-and-client.md)
and [../references/data-kinds.md](../references/data-kinds.md) (section 1, then only
the kinds of data this project has).
Look up options with `lookup_kb.py`; load other `references/` only for needs found
in stage 1.

Everything in this stage goes into `docs/project.json` (`project.py fields plan`
shows how). Write **no other documents** before STOP 2: `render` makes the pack.

## 3.1 Use, extend or build?
Look at `lookup_kb.py --domain readymade` and the industry file. If a ready-made
product covers about 80% of the `in` list, put it beside your own plan in
`decisions` (topic `build-or-buy`) with cost and what would be missing. Say
honestly when buying is better for the user.

## 3.2 Map the data
List every kind of data in `data_map` **before** choosing technology: what, kind,
its one home, size after 1 to 3 years, how long it is kept, how it is backed up.
- Photos, PDF, video and other files: file storage. Facts about them: database.
- Maps, sensor values, search, reports: see the start and split points in the table.
- `copies` only if a requirement or number needs one now. Each copy needs
  `updated_by`, `max_age` and `rebuild`.
- A small project has 2 to 5 lines. The file sizes here decide the disk size and
  delivery cost: correct `server` and `cost` from stage 2 if needed.

## 3.3 Decide the shape
- Default: **one application with clear modules** and one database. Add a
  background worker only if a task takes longer than 1 to 2 seconds.
- Anything more (several services, event streams, serverless) needs a number or
  requirement that proves it.
- Inside the code: vertical slices (one folder per feature); ports and adapters
  for outside services.
- Screens: web app, installable web app, or mobile app, according to who uses it,
  on which device, and whether the internet can drop.

## 3.4 Choose the technologies
For each need: compare open source, managed and paid; pick one. Write in
`technologies`: `name`, `job` (what it does **in this project**), `why`, `kind`,
`monthly_cost`, `layer` (its part of the stack), `version` (the number to install, looked
up today), `supported_until`, `status: in-use`. The user must see the UI framework, the
backend and the database by name and version, also when one product covers two of them:
then write one line for each, for example `Django` (app) and `Django templates` (screens). Parts needed only
after growth: `status: later` with `when`.

Write only what will really be built. Everything `in-use` is later checked
against the code.

Put the main choices in `decisions` with `runner_up` and `door`. Hard-to-undo
ones need `confirmed_by` (see [../protocol/gates-and-changes.md](../protocol/gates-and-changes.md)).

## 3.5 Draw the flows
Two flowcharts in `flows`, each about 5 to 16 boxes with short labels:
- `journey`: what people do, step by step, with the yes/no questions and what
  happens when something goes wrong.
- `system`: devices, application, database, outside services, backup, and how they
  connect.

Box kinds: `person`, `screen`, `system`, `decision`, `data`, `external`.

These two are the overview. They are not the architecture: that comes next.

## 3.6 Go deep: parts, components, paths
Fill `architecture` (`project.py fields architecture` shows one whole branch). Someone
who has never seen the system must be able to build and repair it from this.

1. **Parts** (`in` empty): every device, program, store and outside service that runs or
   is called. Usually 6 to 12.
2. **Components** (`in` = the part): open every program of your own. One component for
   each feature area (orders, menu, payments), for each thing that runs by itself (kind
   `job`), and for shared work such as login or notices. Usually 4 to 10 in the backend,
   3 to 6 in the screens. Split again only where a component still has two jobs. Name
   them after what they do for the user, not "Controller", "Service" or "Utils".
3. For each component: `does` in one sentence; `steps` with the real rules and numbers
   (which check comes first, what is locked, which limit); `interfaces` others use;
   `fails`: what happens **and what the person sees**; `protects`: who may use it;
   `grows`: what becomes slow first, only if true.
4. **Stores:** `holds` lists every table, folder or cache key, what it keeps, its key,
   and the rule that stops doubles.
5. **Links** between components, each with `how` (protocol and format) and `wait`. A link
   that `waits` stops the sender when the other side is down: check its `fails`.
6. **Paths:** at least the main action of each kind of user, and every action with money,
   stock or a deadline. Write `if_fails` at each step that can go wrong.

Not deep enough: "Backend: handles orders". Deep enough: "Orders: locks the dish prices,
checks the coupon, saves order and lines in one transaction; pressing twice gives the same
order". Do not invent parts to look bigger: the deep dive describes the simple system you
chose in 3.3, not a larger one.

## 3.7 The whole system in one picture
The same `architecture` also holds the end-to-end picture, from the person's device to the
last backup. The user sees it first, so it must be complete and true.

1. **`style`**: the architecture style by its usual name (modular monolith, monolith with
   workers, services, microservices, event-driven, serverless, ready-made product, offline
   first ...), from
   [../references/architecture-and-client.md](../references/architecture-and-client.md).
   `why` names the number or request that decides it. `not_chosen`: at least two others,
   each with an honest `why_not` for **this** system; one of them is the style people would
   expect or asked about. `split_when`: a sign you can measure.
   The user wants a style you would not choose? Say once what it costs them (programs to
   run, server size, money, repair), then draw what they decide.
2. **`places`**: everything a part runs on. People's devices, each computer or rented
   server with `size` and `open` (ports and from where), private networks and containers
   inside them (`in`), and each outside company.
3. Every part with an empty `in`, except people: `tier`, `runs` (the innermost place),
   `port` (`none` if it does not listen) and `copies` if more than one.

   | tier | Stands there |
   |---|---|
   | `client` | Browser, phone app, scanner, other machines that call in |
   | `edge` | DNS with CDN, firewall, load balancer, web server, API gateway |
   | `app` | The application, or each service |
   | `async` | Message broker, queue, workers, scheduled programs |
   | `data` | Databases, cache, search index, file storage |
   | `outside` | Companies and systems you call |
   | `care` | Backup, logs, monitoring, deployment |

4. **`later`**: what growth adds, each with a `when` you can measure: load balancer and a
   second copy, cache, queue, read copy of the database, a service split off. A tier that
   is empty today needs a line here. Never draw these as if they existed.
5. Services (more than one part in `app`): each owns its store; two services on one store
   need a reason in `shared`. Draw how they talk (call or message), and in `fails` what
   the others do when one is down.

`render` puts the drawing at the start of `00-ARCHITECTURE.md`.

## 3.8 List the screens
Every screen in `pages`: `id`, `name`, `user`, `device` (`phone` or `desktop`),
`purpose`, `blocks`, and `goto` on buttons so the preview can be clicked through a
whole journey. Use realistic sample data, clearly fake.

Block types: `form` (fields, buttons), `table` (columns, rows), `buttons`, `stats`,
`list`, `text`, `heading`, `notice`, `code` (QR or barcode box).

Follow [../references/simple-screens.md](../references/simple-screens.md). Set
`look` in the record (`accent` colour and a one-line `feel`). The preview has a
phone / desktop switch; every screen must work in both unless the user said otherwise.

Include login and first-time setup (only if people sign in) and the error or "internet is down" state. Each
screen must serve a requirement marked `in`; if it serves none, remove it.

## 3.9 List what the user must arrange, and the rules
In `to_arrange`: everything only they can buy, register or prepare, each with
`what`, `why`, `who`, `time` (how long it takes) and `cost`. Typical: domain,
server or cloud account, internet line, payment provider approval, SMS or WhatsApp
sender registration (can take weeks), app store account, backup place, devices,
staff names, a lawyer's check. Write `[]` only when there is really nothing.

In `rules`: every law or official rule from the industry file that really applies,
each with `rule`, `why`, `we_do` (the field, screen, log or setting that follows it)
and `source`. Check on the official page that it is still right. Most of them are
already requirements from step 1. If one needs something new, the list the user
approved changes: show the addition and ask for the scope again. You give guidance, not legal advice: say so.

## 3.10 Make and check the pack
```bash
python3 $S/project.py check  <project> --gate plan --ready
python3 $S/project.py render <project>
```
This writes `00-PLAN-PACK.md`, `00-REQUIREMENTS.md`, `00-ARCHITECTURE.md`, the flowchart
images and the clickable `00-preview.html`. Open the preview and the images yourself if you can,
and fix overlapping or unclear labels.

## STOP 2
Show in the chat: what it is, the tech table, server and cost, the flowcharts, the
preview link, what they must arrange and how long it takes, what is hard to change
later, what you assumed. Write "estimate" beside every price you did not read on an
official page or in `lookup_kb.py`. Ask: "Shall I build
this, or change something?" **End your turn.**

Then: `project.py approve --gate plan --quote "..."`

## 3.11 After approval (step 3)
Write the architecture document ([template](../templates/03-architecture.md), or
[small-design](../templates/small-design.md) for Tier 1) and a first `AGENTS.md`
([template](../templates/AGENTS-contract.md)).
