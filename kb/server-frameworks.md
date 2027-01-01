# KB: Server Frameworks by Language

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain frameworks -q go` (or rust, php, python, kotlin ...) — no web search needed.*

How to use this list:

1. Start with the first choices in [languages-frameworks.md](./languages-frameworks.md). They fit most systems and have the most help and developers.
2. Come here when the team already knows another language, when an existing system uses one of these, or when a measured need asks for it. Speed tests of "hello world" are not a need: the database is nearly always slower than the framework.
3. Ask who will look after the system in three years. A framework that few people near the user know is a cost.
4. **STOPPED**, **ENDING** and **QUIET** mean: never for a new system. In an existing system, plan the move.
5. Show the user one pick and one runner-up in plain words, never this list.

## 1. JavaScript / TypeScript
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Hono** | Small web framework (Node, Bun, Cloudflare Workers) | APIs that must also run on edge and serverless platforms; typed client | Open Source | **MIT** (few built-in parts: bring your own database and login) |
| **Elysia** | Typed web framework (Bun first) | Very fast typed APIs on Bun with automatic documentation | Open Source | **MIT** (made for Bun; fewer people know it than Fastify) |
| **Koa** | Minimal web framework (Node) | Existing Koa apps; small custom servers | Open Source | **MIT** (everything is an add-on; Fastify or Hono gives more for new work) |
| **hapi** | Configuration-first web framework (Node) | Existing hapi systems; strict input checks | Open Source | **BSD-3** (small community today) |
| **AdonisJS** | Full framework (Node) | Complete TypeScript web apps like Laravel: login, database, mail, queues and tests included | Open Source | **MIT** (best Node choice when you want everything from one team; smaller community than NestJS) |
| **Restify** | REST framework (Node) | Existing Restify services | Open Source | **MIT** (slow development; use Fastify for new work) |
| **Polka** | Tiny web server (Node) | Very small servers and tools | Open Source | **MIT** (**QUIET: last full release in 2018**; use Hono or tinyhttp) |
| **Nitro** | Server toolkit (Node, the server inside Nuxt) | Servers that must deploy to many hosts without changes | Open Source | **MIT** (usually comes with Nuxt; on its own you build the structure) |
| **H3** | Minimal web framework (Node, the base of Nitro) | Tiny portable endpoints | Open Source | **MIT** (a building block, not a full framework) |
| **Sails.js** | Full MVC framework (Node) | Existing Sails apps | Open Source | **MIT** (little activity; use AdonisJS or NestJS for new work) |
| **FeathersJS** | Realtime API framework (Node) | REST and live updates from the same service code | Open Source | **MIT** (small team behind it) |
| **LoopBack** | API framework from IBM (Node) | Large APIs made from an OpenAPI description, many data connectors | Open Source | **MIT** (much structure to learn; few new users) |
| **Moleculer** | Microservices framework (Node) | Several Node services with discovery, retries and message brokers built in | Open Source | **MIT** (only when you really need several services; still below version 1) |
| **Ts.ED** | Structured framework on Express, Koa or Fastify (Node) | Decorator-style TypeScript APIs | Open Source | **MIT** (NestJS has the larger community) |
| **Midway** | Structured framework from Alibaba (Node) | Node teams in China, serverless functions | Open Source | **MIT** (much of the community and help is in Chinese) |
| **Egg.js** | Enterprise framework on Koa from Alibaba (Node) | Existing Egg systems | Open Source | **MIT** (much of the community and help is in Chinese) |
| **Total.js** | Full platform (Node) | Business apps with its own screens, flow editor and storage | Open Source + Paid | **MIT** (own way of doing everything, one small team; the old repository `framework` has stopped, use version 5) |
| **RedwoodJS (GraphQL)** | Full-stack React and GraphQL framework (Node) | Existing Redwood apps | Open Source | **MIT** (**QUIET: the team now works on RedwoodSDK**; do not start new projects on it) |
| **RedwoodSDK** | Server-first React framework (Cloudflare) | React apps that will live on Cloudflare | Open Source | **MIT** (tied to the Cloudflare platform: a one-way choice) |
| **Encore** | Backend framework and tool (TypeScript, Go) | Typed services whose databases, queues and schedules are created from the code | Open Source + Paid Cloud | **MPL-2.0** (the hosted platform is paid and optional; check that you can deploy without it) |
| **Fresh** | Full-stack web framework (Deno) | Existing Fresh sites | Open Source | **MIT** (**built for Deno, whose development is ending**; choose Astro, SvelteKit or Next.js for new work) |
| **Oak** | Web framework (Deno) | None: move away | Open Source | **MIT** (**STOPPED: no fixes, not even for security**; move to Hono) |
| **Aleph.js** | React framework (Deno) | None: move away | Open Source | **MIT** (**STOPPED: no longer maintained**) |
| **uWebSockets.js** | Web and WebSocket server in C++ (Node) | Very many live connections on few servers | Open Source | **Apache-2.0** (not on npm, installed from GitHub; low-level; only after a load test shows the need) |
| **HyperExpress** | Express-like server on uWebSockets.js (Node) | Express style with very high speed | Open Source | **MIT** (one maintainer; not fully Express-compatible) |
| **tinyhttp** | Small Express-like framework (Node) | Small modern servers in Express style | Open Source | **MIT** (small community) |
| **tRPC** | Typed calls between screens and server (TypeScript) | One TypeScript team that owns both the app and its API: no separate API description | Open Source | **MIT** (not for a public API or clients in other languages; runs inside Fastify, Express, Hono or Next.js) |
| **oRPC** | Typed calls plus OpenAPI (TypeScript) | Like tRPC, when outside clients also need a normal API | Open Source | **MIT** (young project) |
| **Apollo Server** | GraphQL server (Node) | GraphQL APIs for many different screens | Open Source + Paid | **MIT** (limit query depth and cost; most small apps are simpler with REST) |
| **GraphQL Yoga** | GraphQL server (Node, Bun, edge) | Light GraphQL servers on any platform | Open Source | **MIT** (limit query depth and cost) |
| **Meteor** | Full-stack realtime platform (Node) | Quick realtime apps with login included | Open Source + Paid Cloud | **MIT** (tied to MongoDB and its own way of working) |
| **Rakkas** | React framework on Vite (Node) | None for new work | Open Source | **MIT** (**QUIET: last release in 2022**) |

## 2. Python
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Flask** | Small web framework (Python) | Small sites and APIs; most examples and add-ons | Open Source | **BSD-3** (login, admin and database are add-ons; Django is faster for record-keeping apps) |
| **Django REST Framework** | API add-on for Django (Python) | APIs on top of a Django system | Open Source | **BSD-3** (the standard choice with Django) |
| **Django Ninja** | Typed API add-on for Django (Python) | FastAPI-style APIs while keeping the Django admin and login | Open Source | **MIT** (smaller community than Django REST Framework) |
| **Litestar** | API framework (Python) | Typed APIs with more built in than FastAPI, several maintainers | Open Source | **MIT** (fewer examples than FastAPI) |
| **Starlette** | Async toolkit (Python, the base of FastAPI) | Small async services and WebSockets | Open Source | **BSD-3** (a building block; FastAPI adds input checks and documentation) |
| **Sanic** | Async web framework with its own server (Python) | Fast async APIs | Open Source | **MIT** (releases are rare; check the last one) |
| **Falcon** | Minimal API framework (Python) | Reliable, fast REST services with few dependencies | Open Source | **Apache-2.0** (no screens, no login) |
| **BlackSheep** | Async web framework (Python) | Fast async APIs with automatic documentation | Open Source | **MIT** (mostly one maintainer) |
| **Quart** | Async version of Flask (Python) | Flask apps that need WebSockets or many slow calls at once | Open Source | **MIT** (some Flask add-ons do not work) |
| **aiohttp** | Async HTTP client and server (Python) | Calling many services at once; small async servers | Open Source | **Apache-2.0** (mostly used as a client; for an API take FastAPI) |
| **Tornado** | Async server (Python) | Existing Tornado systems, long-held connections | Open Source | **Apache-2.0** (older style; FastAPI or Starlette for new work) |
| **Pyramid** | Flexible web framework (Python) | Existing Pyramid systems | Open Source | **Repoze / BSD-like (Permissive)** (few new projects) |
| **Bottle** | One-file web framework (Python) | Tiny tools and devices | Open Source | **MIT** (not for a growing system) |
| **Robyn** | Web framework with a Rust core (Python) | Trying out very fast Python APIs | Open Source | **BSD-2** (still below version 1) |
| **Frappe Framework** | Low-code business framework (Python) | Business apps from form descriptions: lists, rights, reports and printing included; the base of ERPNext | Open Source + Paid Cloud | **MIT** (own way of working; best when your app is mostly forms and records) |

## 3. PHP
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Symfony** | Full framework (PHP) | Long-lived business systems; parts are used by many other PHP tools | Open Source | **MIT** (has long-support versions; more to learn than Laravel) |
| **Slim** | Small framework (PHP) | Small APIs on ordinary PHP hosting | Open Source | **MIT** (bring your own database and login) |
| **CodeIgniter** | Light full framework (PHP) | Simple apps on low-cost shared hosting, easy to learn | Open Source | **MIT** (use version 4; version 3 is old) |
| **CakePHP** | Full framework (PHP) | Record-keeping apps with quick code generation | Open Source | **MIT** (smaller community than Laravel) |
| **Yii 2** | Full framework (PHP) | Existing Yii systems, admin-heavy apps | Open Source | **BSD-3** (a new main version has been in the making for years) |
| **API Platform** | API framework on Symfony or Laravel (PHP) | REST and GraphQL APIs from your data classes | Open Source | **MIT** (hides much; learn Symfony first) |
| **Phalcon** | Full framework as a PHP extension (C) | Speed on existing PHP servers | Open Source | **BSD-3** (the extension must be installed on the server: not possible on most shared hosting) |
| **Spiral** | Long-running application framework (PHP, with RoadRunner) | Fast PHP services with queues and gRPC | Open Source | **MIT** (small community; needs its own server process) |
| **Hyperf** | Coroutine microservice framework (PHP, Swoole) | Very busy PHP services | Open Source | **MIT** (much of the community and help is in Chinese; needs the Swoole extension) |
| **Lumen** | Small version of Laravel (PHP) | None: move away | Open Source | **MIT** (**STOPPED: the repository is archived**; use Laravel itself) |
| **Laminas MVC** | Full framework, formerly Zend (PHP) | Existing Zend / Laminas systems only | Open Source | **BSD-3** (**ENDING: security fixes only, its makers say move to Mezzio**: https://getlaminas.org/blog/2026-03-06-laminas-mvc-eol-schedule.html) |

## 4. Java / Kotlin / Scala
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Quarkus** | Full framework (Java, Kotlin) | Java services that must start fast and use little memory, containers and Kubernetes | Open Source | **Apache-2.0** (has long-support versions; fewer developers than Spring Boot) |
| **Micronaut** | Full framework (Java, Kotlin, Groovy) | Small, quickly starting Java services and serverless functions | Open Source | **Apache-2.0** (fewer developers than Spring Boot) |
| **Ktor** | Web framework from JetBrains (Kotlin) | Kotlin servers, also together with an Android app | Open Source | **Apache-2.0** (light: bring your own database and login) |
| **Javalin** | Small web framework (Java, Kotlin) | Simple REST services without much to learn | Open Source | **Apache-2.0** (small on purpose; no login or database part) |
| **Vert.x** | Event-driven toolkit (Java, Kotlin) | Very many connections and messages at once | Open Source | **EPL-2.0 / Apache-2.0** (never block its event loop: needs experienced developers) |
| **Helidon** | Microservice libraries from Oracle (Java) | Java microservices, MicroProfile standard | Open Source | **Apache-2.0** (small community outside Oracle) |
| **Dropwizard** | REST service framework (Java) | Stable, plain REST services with health checks and metrics | Open Source | **Apache-2.0** (older style, still cared for) |
| **Jooby** | Modular web framework (Java, Kotlin) | Small to medium Java web apps | Open Source | **Apache-2.0** (mostly one maintainer) |
| **http4k** | Functional HTTP toolkit (Kotlin) | Kotlin services that are easy to test | Open Source + Paid | **⚠️ Apache-2.0 core, other parts under commercial terms** (read the LICENSE file for the parts you use) |
| **Play Framework** | Full framework (Scala, Java) | Existing Play systems, Scala web apps | Open Source | **Apache-2.0** (kept alive by volunteers since Lightbend left it) |
| **Grails** | Full framework on Spring Boot (Groovy) | Existing Grails systems, quick record-keeping apps | Open Source | **Apache-2.0** (now at the Apache foundation; few new developers) |
| **Apache Pekko HTTP** | HTTP toolkit (Scala, Java) | Moving away from Akka HTTP; streaming services | Open Source | **Apache-2.0** (the free follow-up of Akka, whose licence changed) |
| **http4s** | Functional HTTP library (Scala) | Scala teams that use Cats Effect | Open Source | **Apache-2.0** (needs strong functional Scala knowledge) |
| **ZIO HTTP** | Functional HTTP library (Scala) | Scala teams that use ZIO | Open Source | **Apache-2.0** (needs strong functional Scala knowledge) |
| **Spark (Java)** | Small web framework (Java) | None: move away | Open Source | **Apache-2.0** (**QUIET: no change since 2022**; Javalin is its natural follow-up; not the same as Apache Spark) |

## 5. Go
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Go standard library (net/http)** | Built-in web server (Go) | Most small and medium Go services: routing by method and path is built in | Open Source | **BSD-3** (start here; add a framework only for a clear reason) |
| **Gin** | Web framework (Go) | REST APIs; the best-known Go framework, most examples | Open Source | **MIT** (own context type; no database or login part) |
| **Echo** | Web framework (Go) | REST APIs with clear errors and many middlewares | Open Source | **MIT** (as good as Gin; pick what the team knows) |
| **Chi** | Router (Go) | Services that stay close to the standard library | Open Source | **MIT** (a router only: simple to leave again) |
| **Fiber** | Express-like framework on fasthttp (Go) | Teams coming from Express; high speed | Open Source | **MIT** (not built on net/http: many standard Go parts need an adapter) |
| **Huma** | API framework with OpenAPI (Go) | Go APIs with automatic documentation and input checks | Open Source | **MIT** (works on top of your router; small team) |
| **Connect** | Typed service calls, gRPC-compatible (Go and others) | Calls between services and from browsers with one description | Open Source | **Apache-2.0** (needs Protobuf files and a build step) |
| **go-zero** | Microservices framework (Go) | Several Go services with limits, retries and generated code | Open Source | **MIT** (much of the community and help is in Chinese; only for real microservices) |
| **Kratos** | Microservices framework (Go) | Go microservices with gRPC and HTTP from one description | Open Source | **MIT** (much of the community and help is in Chinese) |
| **Hertz** | HTTP framework from ByteDance (Go) | Very busy Go services | Open Source | **Apache-2.0** (own network layer; only when speed is measured to be the problem) |
| **GoFrame** | Full framework (Go) | Go teams that want database, cache and configuration from one source | Open Source | **MIT** (much of the community and help is in Chinese) |
| **Beego** | Full MVC framework (Go) | Existing Beego systems | Open Source | **Apache-2.0** (older style, slower development) |
| **Iris** | Full web framework (Go) | Existing Iris systems | Open Source | **BSD-3** (mostly one maintainer) |
| **Buffalo** | Full-stack framework (Go) | Existing Buffalo apps | Open Source | **MIT** (few changes; check activity before you depend on it) |
| **Gorilla mux** | Router (Go) | Existing Gorilla systems | Open Source | **BSD-3** (**QUIET: no change since 2024**; the standard library or Chi does the same) |
| **Revel** | Full-stack framework (Go) | None: move away | Open Source | **MIT** (**QUIET: no change since 2022**) |
| **PocketBase** | Ready backend in one file (Go, SQLite) | Small apps and first versions: database, login, files, live updates and an admin screen in one program | Open Source | **MIT** (moved away from GitHub in 2026, so the old repository looks stopped; below version 1; one server only, mostly one maintainer) |

## 6. Rust
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Axum** | Web framework from the Tokio team (Rust) | The usual first choice for Rust APIs | Open Source | **MIT** (still below version 1: expect small breaking changes) |
| **Actix Web** | Web framework (Rust) | Very fast, mature Rust APIs | Open Source | **MIT / Apache-2.0** (own runtime style; as good a choice as Axum) |
| **Loco** | Full-stack framework on Axum (Rust) | Rust apps in Rails style: database, jobs and login included | Open Source | **Apache-2.0** (young; small community) |
| **Rocket** | Web framework (Rust) | Friendly Rust apps with forms and templates | Open Source | **MIT / Apache-2.0** (long pauses between releases in the past) |
| **Salvo** | Web framework (Rust) | Rust APIs with documentation and HTTP/3 built in | Open Source | **MIT / Apache-2.0** (small team) |
| **Poem** | Web framework with OpenAPI (Rust) | Rust APIs with automatic documentation | Open Source | **MIT / Apache-2.0** (few changes lately) |
| **ntex** | Network and web framework (Rust) | Network services beyond HTTP | Open Source | **MIT / Apache-2.0** (small community) |
| **Warp** | Filter-based web framework (Rust) | Existing Warp services | Open Source | **MIT** (slow development; Axum for new work) |
| **Gotham** | Web framework (Rust) | Existing Gotham services | Open Source | **MIT / Apache-2.0** (little used; Axum for new work) |
| **Tide** | Web framework on async-std (Rust) | None: move away | Open Source | **MIT / Apache-2.0** (**QUIET: last release in 2021**) |

## 7. Ruby
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Sinatra** | Small web framework (Ruby) | Small sites and APIs | Open Source | **MIT** (bring your own database and login) |
| **Hanami** | Full framework (Ruby) | Ruby apps with clearly separated parts | Open Source | **MIT** (much smaller community than Rails) |
| **Roda** | Routing toolkit (Ruby) | Fast small Ruby apps that grow by plugins | Open Source | **MIT** (mostly one very steady maintainer) |
| **Grape** | REST API framework (Ruby) | APIs inside or beside a Rails app | Open Source | **MIT** (API only) |
| **Padrino** | Full framework on Sinatra (Ruby) | Existing Padrino apps | Open Source | **MIT** (few users; still below version 1) |

## 8. C# / F#
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **FastEndpoints** | API framework on ASP.NET Core (C#) | Business APIs with one class for each request | Open Source | **MIT** (small team; plain ASP.NET Core does the same with more typing) |
| **ABP Framework** | Business app framework on ASP.NET Core (C#) | Large business systems: users, rights, several customers and modules ready | Open Source + Paid | **⚠️ LGPL-3.0** (the nicer screens and modules are paid; much to learn) |
| **Giraffe** | Functional web framework on ASP.NET Core (F#) | F# teams | Open Source | **Apache-2.0** (few F# developers to hire) |

## 9. Swift, Dart, Elixir, Erlang, Gleam
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Vapor** | Web framework (Swift) | Servers by teams that write iPhone apps | Open Source | **MIT** (few server developers know Swift; version 5 is still in test, use version 4) |
| **Hummingbird** | Light web framework (Swift) | Small Swift services | Open Source | **Apache-2.0** (small community) |
| **Serverpod** | Full backend for Flutter apps (Dart) | Flutter teams that want one language for app and server | Open Source + Paid Cloud | **⚠️ SSPL for the server package, BSD-3 for the client** (fine for your own app; not for offering it as a service; get legal advice if unsure) |
| **Dart Frog** | Small backend framework (Dart) | Small APIs for a Flutter app | Open Source | **MIT** (few parts ready; kept by the community) |
| **Shelf** | Web server building block (Dart) | Small Dart servers | Open Source | **BSD-3** (from the Dart team; a building block only) |
| **Phoenix** | Full framework (Elixir) | Very many live users, chat and live screens with little JavaScript | Open Source | **MIT** (very stable under load; few developers to hire in many countries) |
| **Ash** | Application framework for Phoenix (Elixir) | Elixir business apps described as data and actions | Open Source | **MIT** (learn Phoenix first) |
| **Plug** | Web building block (Elixir) | Small Elixir services; the base of Phoenix | Open Source | **Apache-2.0** (a building block, not a full framework) |
| **Cowboy** | HTTP server (Erlang) | Erlang and Elixir systems | Open Source | **ISC (Permissive)** (low-level) |
| **Wisp** | Web framework (Gleam) | Gleam projects | Open Source | **Apache-2.0** (very young language and community) |

## 10. C++
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Drogon** | Web framework (C++) | C++ servers with database access and WebSockets | Open Source | **MIT** (C++ web apps need experts and careful security checks) |
| **userver** | Async service framework (C++) | Large, busy C++ services with many connections | Open Source | **Apache-2.0** (comes from Yandex; check your own rules about the source) |
| **Crow** | Small web framework (C++) | Adding a small API to a C++ program | Open Source | **BSD-3** (small on purpose) |
| **cpp-httplib** | One-file HTTP library (C++) | A simple server or client inside a C++ program | Open Source | **MIT** (one thread per connection: not for heavy traffic) |
| **Oat++** | Web framework (C++) | Existing Oat++ services, small devices | Open Source | **Apache-2.0** (**QUIET: last release in 2024**) |
| **Pistache** | REST toolkit (C++) | Existing Pistache services | Open Source | **Apache-2.0** (still below version 1) |

## 11. Other Languages
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Ring** | Web building block (Clojure) | Clojure web apps | Open Source | **MIT** (combine with Reitit for routing) |
| **Reitit** | Routing library (Clojure) | Clojure APIs with data checks | Open Source | **⚠️ EPL-1.0** (weak copyleft: changes to the library itself stay open) |
| **Servant** | Typed API library (Haskell) | Haskell APIs described as types | Open Source | **BSD-3** (needs Haskell experts) |
| **Yesod** | Full framework (Haskell) | Haskell web apps | Open Source | **MIT** (needs Haskell experts) |
| **Dream** | Web framework (OCaml) | OCaml web apps | Open Source | **MIT** (very small community) |
| **Mojolicious** | Full framework (Perl) | Keeping Perl systems modern | Open Source | **Artistic-2.0 (Permissive)** (few Perl developers to hire) |
| **Kemal** | Small web framework (Crystal) | Crystal projects | Open Source | **MIT** (very small community) |
| **OpenResty** | Web platform on Nginx (Lua) | Gateways and special rules inside the web server | Open Source | **BSD-2** (not for a whole business app) |
| **Plumber** | API from R code (R) | Offering a statistics model as an API | Open Source | **MIT** (one request at a time per process; keep it behind the main app) |
