# Where, when and why: data-access-tools

One row for each tool in [`../data-access-tools.md`](../data-access-tools.md), which has the use, the price and the licence.

## 1. JavaScript / TypeScript

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Prisma** | TypeScript apps with SQL | Beginners or mixed teams | Easiest to read and good migrations; Drizzle is closer to SQL |
| **Drizzle ORM** | TypeScript apps, serverless | The team knows SQL | Light and no hidden queries; Prisma explains more |
| **Kysely** | TypeScript apps | You want SQL with types and nothing else | No magic; migrations and links are your work |
| **TypeORM** | Existing NestJS apps | Only when it already runs | Classes like in Java; Prisma or Drizzle find more mistakes |
| **MikroORM** | TypeScript apps with rich rules | Many linked objects change together | Saves all changes at once, Prisma does not work that way; small team |
| **Sequelize** | Existing Node apps | Only when it already runs | Old and known; weaker types than newer ones |
| **Knex** | Existing Node apps | Simple queries and migrations | Easy and stable; Kysely is the typed follower |
| **Mongoose** | Node with MongoDB | You have chosen MongoDB | Gives rules to documents; not for SQL |
| **Objection.js** | Existing Knex apps | Only when it already runs | Comfort on top of Knex; no new functions come |

## 2. Python

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **SQLAlchemy** | Python apps outside Django | FastAPI, Flask, data jobs | Strongest Python tool, from simple to hard queries; Django has its own |
| **Alembic** | Apps with SQLAlchemy | Every change of tables | Writes the change for you; check it before running |
| **SQLModel** | FastAPI apps | Small to middle apps | One class instead of two; for hard cases use SQLAlchemy directly |
| **Tortoise ORM** | Async Python apps | You like Django's way but not Django | Easy async; SQLAlchemy has more help |
| **Peewee** | Scripts, small tools | Few tables | Learned in an hour and very light; SQLAlchemy is better for many tables and hard queries |

## 3. Java, Kotlin and .NET

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Hibernate ORM** | Java business apps | Spring Boot or Quarkus | The Java standard; jOOQ when SQL matters more |
| **jOOQ** | Java with much SQL | Reports and hard queries | SQL is checked by the compiler; more writing for simple saves |
| **MyBatis** | Java with hand-written SQL | Database experts write the SQL | Full control; much more writing than Hibernate |
| **Exposed** | Kotlin services | Ktor apps | Queries are written in Kotlin and checked by the compiler; Hibernate has more functions and help |
| **Entity Framework Core** | .NET apps | Nearly every .NET app | Migrations and queries in C#; Dapper for the few very fast ones |
| **Dapper** | .NET apps | Reports and hot queries | Almost as fast as plain SQL; no change tracking |

## 4. Go, Rust, PHP and Others

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **sqlc** | Go apps | The team likes SQL | Mistakes show before running, GORM's show after |
| **GORM** | Go apps | Quick start, simple tables | Needs the least code of all Go tools; hides the SQL, so slow queries are harder to see than with sqlc |
| **Ent** | Large Go apps | Many links between tables | The compiler checks all links between tables, GORM finds mistakes only when running; creates a lot of code |
| **Bun ORM** | Go apps | Light ORM with SQL feeling | Closer to real SQL than GORM and light; fewer users |
| **SQLx** | Rust apps | You write SQL yourself | Checks SQL against the real database while building |
| **Diesel** | Rust apps | Strict types matter most | Finds most mistakes early; hard messages |
| **SeaORM** | Rust web apps | You want ORM comfort | Async and friendly; less exact than Diesel |
| **Eloquent** | Laravel apps | Always with Laravel | Shortest code in PHP; Doctrine is stricter |
| **Doctrine ORM** | Symfony apps | Long-lived PHP systems | Keeps business code free of database code; more to learn |
| **Active Record** | Rails apps | Always with Rails | Very little code; watch hidden queries |
| **Ecto** | Elixir apps | Always with Phoenix | Queries are visible and safe; only Elixir |

## 5. Database Changes, Access and Design

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Flyway** | Java and mixed teams | Plain numbered SQL files | Very simple idea; Liquibase has more forms |
| **Liquibase** | Companies with several databases | Strict records and roll-back | Same change for many databases; licence changed, so read it |
| **Atlas** | Any language | You want dangerous changes found before release | Compares wanted and real state, Flyway only runs files |
| **dbmate** | Any language | Small project, plain SQL | One small program and plain SQL files, for any language; no undo of complex changes or checks as Atlas has |
| **pgroll** | Large busy PostgreSQL | No standstill allowed | Old and new version work at the same time; only PostgreSQL |
| **Hasura** | Apps that need many data calls | Team wants GraphQL now | API in minutes with live data; business rules need extra code |
| **PostgREST** | Internal tools, Supabase base | Tables are the API | No server code; rights only in the database |
| **DBeaver** | Developer computer | Many kinds of databases | One program for all; pgAdmin knows PostgreSQL deeper |
| **pgAdmin** | Care of PostgreSQL | You run PostgreSQL yourself | Made for it, free; slower to use than DBeaver |
| **Adminer** | Small servers, emergencies | A quick look without installing | One PHP file shows the whole database; that is also the danger, so remove it after use |
