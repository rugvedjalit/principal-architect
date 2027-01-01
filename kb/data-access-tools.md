# KB: Data Access: ORMs, Query Builders and Database Changes

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain orm -q <word>` — no web search needed.*

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. JavaScript / TypeScript
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Prisma** | ORM with own schema file (TypeScript) | Typed access and migrations that beginners can read | Open Source + Paid Cloud | **Apache-2.0** (very complex queries need raw SQL) |
| **Drizzle ORM** | Typed SQL builder and ORM (TypeScript) | Teams that know SQL and want light code | Open Source | **Apache-2.0** (check that the version you install is a finished one) |
| **Kysely** | Typed query builder (TypeScript) | SQL with full typing and no magic | Open Source | **MIT** (migrations are basic) |
| **TypeORM** | ORM with classes (TypeScript) | Existing NestJS apps | Open Source | **MIT** (had long quiet times; check every migration it makes) |
| **MikroORM** | ORM with unit of work (TypeScript) | Rich business models in Node | Open Source | **MIT** (small team) |
| **Sequelize** | ORM (Node) | Existing Sequelize apps | Open Source | **MIT** (looks for new maintainers; weaker typing than the newer ones) |
| **Knex** | Query builder (Node) | Existing apps, simple migrations | Open Source | **MIT** (little typing; few changes) |
| **Mongoose** | Models for MongoDB (Node) | Apps that already use MongoDB | Open Source | **MIT** (rules live in the app, not in the database) |
| **Objection.js** | ORM on Knex (Node) | Existing apps | Open Source | **MIT** (in maintenance only) |

## 2. Python
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **SQLAlchemy** | ORM and SQL toolkit (Python) | The usual choice outside Django | Open Source | **MIT** (learn sessions well; use the 2.x style) |
| **Alembic** | Migrations for SQLAlchemy (Python) | Step-by-step database changes | Open Source | **MIT** (read every made migration before you run it) |
| **SQLModel** | Models for FastAPI on SQLAlchemy (Python) | One class for table and API | Open Source | **MIT** (still below version 1) |
| **Tortoise ORM** | Async ORM (Python) | Small async apps | Open Source | **Apache-2.0** (smaller community than SQLAlchemy) |
| **Peewee** | Small ORM (Python) | Scripts and small apps | Open Source | **MIT** (one maintainer) |

## 3. Java, Kotlin and .NET
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Hibernate ORM** | ORM (Java) | Spring Boot and Quarkus business apps | Open Source | **Apache-2.0** (watch for hidden extra queries (N+1)) |
| **jOOQ** | Typed SQL (Java) | Java teams that want full SQL | Open Source + Paid | **Apache-2.0** (free with open source databases; paid for Oracle and SQL Server) |
| **MyBatis** | SQL mapper (Java) | SQL in own files, common in Asia | Open Source | **Apache-2.0** (you write all SQL) |
| **Exposed** | SQL library from JetBrains (Kotlin) | Kotlin services with Ktor | Open Source | **Apache-2.0** (Kotlin only) |
| **Entity Framework Core** | ORM (.NET) | The usual choice for .NET | Open Source | **MIT** (watch for hidden extra queries) |
| **Dapper** | Small SQL mapper (.NET) | Fast hand-written SQL | Open Source | **Apache-2.0** (no migrations) |

## 4. Go, Rust, PHP and Others
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **sqlc** | Makes typed Go from SQL | Go teams that like plain SQL | Open Source | **MIT** (queries that change shape need other tools) |
| **GORM** | ORM (Go) | Quick start in Go | Open Source | **MIT** (mistakes show only when it runs) |
| **Ent** | ORM with schema in code (Go) | Larger Go models with many links | Open Source | **Apache-2.0** (made code is large) |
| **Bun ORM** | SQL-first ORM (Go) | Light typed access | Open Source | **BSD-2** (not the JavaScript runtime Bun) |
| **SQLx** | Checked SQL (Rust) | Rust services: SQL is checked while building | Open Source | **Apache-2.0** (the build needs the database or saved query files) |
| **Diesel** | ORM (Rust) | Strictly typed queries | Open Source | **Apache-2.0** (long error messages) |
| **SeaORM** | Async ORM (Rust) | Rust web apps in ORM style | Open Source | **Apache-2.0** (smaller community) |
| **Eloquent** | ORM of Laravel (PHP) | Laravel apps | Open Source | **MIT** (watch for hidden extra queries) |
| **Doctrine ORM** | ORM (PHP) | Symfony apps | Open Source | **MIT** (more to learn than Eloquent) |
| **Active Record** | ORM of Rails (Ruby) | Rails apps | Open Source | **MIT** (watch for hidden extra queries) |
| **Ecto** | Data layer (Elixir) | Phoenix apps | Open Source | **Apache-2.0** (Elixir only) |

## 5. Database Changes, Access and Design
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Flyway** | Migrations in plain SQL (any language) | Simple numbered SQL files | Open Source + Paid | **Apache-2.0** (undo and some checks are paid) |
| **Liquibase** | Migrations (any language) | Many database brands, strict change records | Source-Available + Paid | **⚠️ FSL for version 5 and later** (not open source: read it before business use) |
| **Atlas** | Schema as code (any language) | Compares the wanted and the real database, checks dangerous changes | Open Source + Paid | **Apache-2.0** (some checks are paid) |
| **dbmate** | Small migration tool (any language) | Plain SQL in any project | Open Source | **MIT** (small on purpose) |
| **pgroll** | Changes without downtime (PostgreSQL) | Large busy tables that cannot be locked | Open Source | **Apache-2.0** (PostgreSQL only; try it on a copy first) |
| **Hasura** | GraphQL API from a database | Fast APIs over existing tables | Open Source + Paid | **Apache-2.0** (rights are set in its rules: test them well) |
| **PostgREST** | REST API from PostgreSQL | APIs made only of tables and database rules | Open Source | **MIT** (all rights live in the database: needs PostgreSQL skill) |
| **DBeaver** | Database program for the desktop | Looking into any database | Open Source + Paid | **Apache-2.0** (more databases in the paid version; never edit live data by hand) |
| **pgAdmin** | PostgreSQL admin program | Looking after PostgreSQL | Open Source | **PostgreSQL License** (do not open it to the internet) |
| **Adminer** | One-file database page (PHP) | Small servers | Open Source | **Apache-2.0 / GPL-2.0** (remove it after use: often attacked) |
