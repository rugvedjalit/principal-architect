# Changelog

Versions follow [Semantic Versioning](https://semver.org).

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
