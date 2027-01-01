# Changelog

Versions follow [Semantic Versioning](https://semver.org).

## 2.8.0 (2027-01-02)

### Removed
- 83 old tools are out of the tables: projects that have ended (for example AngularJS, Deno, free
  MinIO, Ingress-NGINX, Xamarin) and old ones with a better choice for new work (for example COBOL,
  Hadoop, Joomla, Heroku, CakePHP). 1,089 rows are left. Older tools that many teams still use and
  that are looked after stay (for example Jenkins, webpack, Jest, Express).

### Added
- `kb/retired.json`: the 83 names, each with what to use instead. A search for one says so, and
  `check` refuses it in a plan unless `keep_because` explains it.

## 2.7.0 (2027-01-02)

### Added
- `kb/guide/`: where to use, when to use and why to use each of the 1,172 tools, and what it does
  better or worse than the others. It says plainly when a tool is only for systems that already have it.
- `lookup_kb.py` prints these lines when five or fewer tools are found, or with `--why`, so that wide
  searches stay short. `--json` always has them.
- `refresh_kb.py --check` fails when a tool has no such line.

## 2.6.0 (2027-01-02)

### Added
- 674 more tools in eleven new tables, so that every kind of technology has a wide choice, not only
  frameworks: web screens and UI parts, database access (ORM), testing and code checks, data
  pipelines, reports, machine learning and AI apps, more databases, clouds, containers and build
  servers, login, payments, monitoring, content systems, automation, queues, live and email tools,
  phone, desktop, game and device technology, languages, gateways and private networks.
- New search subjects: orm, ui, testing, analytics, cms, automation, kubernetes, cloud, games, devices,
  vpn and others. Rows of the asked subject come first; a search under the wrong subject looks everywhere.
- 13 more projects without a future are refused in new plans (for example Ingress-NGINX, Flowise,
  Create React App, Opsgenie, Xamarin). Found by reading the official notice of every project.

## 2.5.0 (2027-01-02)

### Added
- `kb/server-frameworks.md`: 133 server frameworks by language (JavaScript, Python, PHP, Java,
  Kotlin, Scala, Go, Rust, Ruby, C#, Swift, Dart, Elixir, C++ and others), each with its use,
  its licence, its weak side, its official source and its newest release. Bun and Deno as runtimes.
- Projects without a future are marked STOPPED, ENDING or QUIET, come last in every search, and
  `check` refuses a plan that starts on one (Deno, Fresh, Oak, Aleph.js, Lumen, Laminas MVC, Tide,
  Revel, Spark for Java, Rakkas, the free MinIO). An existing system can say `keep_because`.
- Products without any change for 18 months are shown as quiet.

### Fixed
- Searching for a short word such as "go" or "ai" no longer finds "good" and "email".
- Test versions (alpha, beta, rc) are no longer shown as the newest release (Node.js, Tauri, Neo4j and others).

## 2.4.0 (2027-01-02)

### Added
- The end-to-end system architecture in one picture. `architecture` now also names the
  `style` (monolith, services, microservices, event-driven, serverless ...) with the
  reason, the styles not chosen and the sign to change; the `places` everything runs on,
  with size and open ports; the `tier`, place, port and copies of every part; and what
  comes `later` with growth.
- `00-ARCHITECTURE.md` starts with the drawing (Mermaid), the places, the styles not
  chosen and the growth steps.
- The plan is not ready while a part has no place, a server does not say which ports are
  open, a tier is silently empty, or two microservices share a store without a reason.

### Compatibility
- Only new records (`"format": "2.4"`) need this. In older records it is checked when `places` is there.

## 2.3.0 (2027-01-01)

### Added
- Deep dive: `architecture` in the record splits the system into parts and each part into
  its components, with what happens inside, interfaces, tables, failure, protection and
  growth; links with protocol and waiting; and the important actions step by step.
  `render` writes it to `00-ARCHITECTURE.md`.
- The plan is not ready while a program is not opened up, a component is not connected, a
  request has no responsible part, a tool of the stack is missing in it, or a path uses a
  link that does not exist.
- Before launch, the code folders named in it must exist.

### Compatibility
- Only new records (`"format": "2.3"`) need this. In older records it is checked when it is there.

## 2.2.0 (2027-01-01)

### Added
- The plan names the whole tech stack. Each technology has a `layer` (UI framework,
  backend, database, cache, files, login, web server, outside services, hosting, backup,
  tools), a `version` and `supported_until`. The plan pack shows them.
- The plan is not ready without a UI framework, a backend and a database, or a reason in
  `stack_notes`; nor with a version that no longer gets security fixes.
- Another main version after the yes needs a new yes. Small updates do not.

### Compatibility
- Only new records (`"format": "2.2"`) need this. Projects started with 2.0 or 2.1 keep working.

## 2.1.0 (2027-01-01)

### Added
- `industries/`: healthcare, education, online shop, restaurant and hotel, real estate
  and maps, finance, HR and payroll, factory and stock, government and NGO, company
  website, and a method for every other field. Each has users, questions, actions that
  must never go wrong, rules with their source, ready-made products and mistakes.
- `references/data-kinds.md`: how to keep images, PDF, Office files, video, maps and GIS,
  sensor values, medical images, 3D, money and stock; one home for each kind of data;
  how copies stay in step and are rebuilt; files and database backed up together.
- Tables for files and images, maps and GIS, industry protocols, and ready-made
  products: about 180 more products with official sources.
- Rules for messages: repeats, order, overload, version changes, failed messages.
- `data_map` and `rules` in the project record, shown in the plan pack and checked.
- A rented server needs `price_from`: a real machine and its price. Prices that cannot
  be true are refused, so a plan is not bent to fit the budget.

### Changed
- Development only: the agent may never buy, subscribe, open accounts or handle payment
  details. A yes to the plan is a yes to building, not to paying.
- Data is mapped **before** the plan is approved, because it can change server and cost.
- The plan compares "use a ready-made product" with "build".
- `refresh_kb.py` also opens the links of the rules and warns when they are old.

### Compatibility
- Projects started with 2.0 keep working. Only new records (`"format": "2.1"`) need
  `project.industry`, `data_map`, `rules` and `server.price_from`.

### Known limits
- Indian Reserve Bank pages could not be read automatically: finance rows marked ○ must
  be checked on rbi.org.in. All rules are guidance, not legal advice.

## 2.0.0 (2027-01-01)

Version 1 let agents build too much before the user agreed, and accepted "tested"
claims that nobody had run. Version 2 fixes both.

### Added
- Four steps with three stops: Understand, Plan, Build, Prove. The agent waits for
  the user's yes after the requirements, after the plan and at the end.
- `docs/project.json`, one record of the user's words, answers, approvals,
  decisions, changes and tests. An approval closes if what was approved changes.
- A plan pack for non-technical people: technology table, server size, cost,
  flowcharts, clickable screens and a list of what the user must arrange.
- `prove.py` runs the tests and records what really happened. `verify_handoff.py`
  decides the verdict by comparing plan, documents, code and recorded tests.
- Event mode in the capacity estimator: can the desks serve everyone, and how long
  is the wait after a rush?
- Tables for languages and frameworks, your own server, and SMS, WhatsApp and push.
- Official sources for 320 products in `kb/sources.json`, and `refresh_kb.py` to
  check licences, releases, support dates and broken links.
- Short documents for small projects; documents in any language.
- Stages 11 (build) and 12 (prove and hand over).

### Changed
- At most 7 plain questions, including which server the user already owns.
- About 20 licence entries corrected, for example EMQX, immudb, Memgraph, Redpanda
  and Soketi.
- Backup advice depends on how much work the user can afford to lose.

### Breaking
- `verify_handoff.py` needs `docs/project.json` and a `--phase`. Projects made with
  version 1 must create the record first: `project.py init <project>`.
- The verdict typed into a document no longer counts.

### Known limits
- The checker cannot judge whether a design is wise or a test is good, and cannot
  stop somebody who forges the record on purpose.

## 1.0.0 (2026-12-30)

First release, later renamed to `principal-architect`.
