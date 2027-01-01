# Where, when and why: server-frameworks

One row for each tool in [`../server-frameworks.md`](../server-frameworks.md), which has the use, the price and the licence.

## 1. JavaScript / TypeScript

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Hono** | APIs on Cloudflare, Bun, Node | The same code must run on several platforms | Runs everywhere and is tiny; Fastify has more add-ons on Node |
| **Elysia** | APIs on Bun | You have chosen Bun | Types reach the client by themselves; few people outside Bun know it |
| **Koa** | Existing Koa apps | Only when it already runs | Cleaner than old Express; Fastify gives more today |
| **hapi** | Existing hapi systems | Only when it already runs | Strict settings and checks; Fastify has more users |
| **AdonisJS** | Whole web apps in TypeScript | You want "Laravel in Node" | Login, database and mail included, NestJS and Fastify leave them to you |
| **Restify** | Existing REST services | Only when it already runs | Made for pure APIs; Fastify is quicker and more active |
| **Polka** | Only where it already runs | Only when it already runs | Was smaller than Express; last full release in 2018, so use Hono or tinyhttp |
| **Nitro** | Servers that change their host | You must deploy to many platforms | One build for many hosts; Hono is simpler for a pure API |
| **H3** | Small endpoints, inside Nuxt | You write for Nuxt or Nitro | Tiny and portable; alone it offers less than Hono |
| **Sails.js** | Existing Sails apps | Only when it already runs | Was the "Rails of Node"; AdonisJS is more active now |
| **FeathersJS** | Live apps | The same data must come by API and live | Live events without extra code; small team behind it |
| **LoopBack** | Large company APIs | API description comes first and many data sources | Writes much code from OpenAPI; heavier than NestJS |
| **Moleculer** | Several Node services | You really split into services | Discovery and retries included; NestJS is better known |
| **Ts.ED** | Structured TypeScript APIs | You like decorators and Express add-ons | Lighter than NestJS; fewer users |
| **Midway** | Node teams in China | Alibaba Cloud and its functions | Fits Alibaba tools; NestJS elsewhere |
| **Egg.js** | Existing systems in China | Only when it already runs | Good rules for big teams; Midway is its follower |
| **Total.js** | Small business platforms | One developer builds everything in its way | Much included without other packages; few people know it |
| **RedwoodJS (GraphQL)** | Existing Redwood apps | Only when it already runs | Was complete for start-ups; Next.js or RedwoodSDK now |
| **RedwoodSDK** | React apps on Cloudflare | You stay on Cloudflare for good | Uses all Cloudflare parts directly; Next.js runs in more places |
| **Encore** | Backends on AWS or Google | You want cloud parts made from code | No separate cloud files; you follow its way |
| **Fresh** | Only sites already built on it | Until the move away from Deno | Sends very little JavaScript; but it needs Deno, which is ending, so use Astro or SvelteKit |
| **Oak** | Only old Deno servers | Move now, no security fixes come | Not better any more; Hono is the closest follower |
| **Aleph.js** | Only old sites | Until you have moved away | Not better any more: nobody maintains it; use Next.js or Astro |
| **uWebSockets.js** | Live servers | A test shows Node's normal server is too slow | Far more connections per server; low-level and not on npm |
| **HyperExpress** | Very busy APIs in Express style | Express was measured as the brake | Express habits with more speed; one maintainer |
| **tinyhttp** | Small Node servers | You like Express but want modern code | Smaller than Express; fewer users |
| **tRPC** | Between your own React app and Node server | One TypeScript team owns both sides | No API description needed and errors show while typing; not for outside clients |
| **oRPC** | Same as tRPC | Outside clients need the API too | Also gives OpenAPI, tRPC does not by itself; younger |
| **Apollo Server** | GraphQL for several apps | Web, phone and partners need different data | Best known GraphQL server; REST is simpler for one app |
| **GraphQL Yoga** | GraphQL on any platform | You want GraphQL without the Apollo company | Lighter than Apollo; fewer ready extras |
| **Meteor** | Live apps, chat, games | One small team builds all with MongoDB | Live data without extra work; hard to leave |
| **Rakkas** | Only old sites | Until you have moved away | Was a light Next.js; no release since 2022, use React Router or Next.js |

## 2. Python

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Flask** | Small Python sites and APIs | A few pages or one small service | Very easy; Django when you need login and admin, FastAPI for APIs |
| **Django REST Framework** | API of a Django app | You have Django and a phone app or React | Rights and forms of Django reused; older style than Ninja |
| **Django Ninja** | API of a Django app | You have Django and like FastAPI's way | Less code than REST Framework; fewer add-ons |
| **Litestar** | Python APIs | You want more built in than FastAPI | Sessions, cache and checks included; smaller community |
| **Starlette** | Base of other Python tools | You build a small async service | The light core of FastAPI; FastAPI is easier |
| **Sanic** | Fast Python APIs | Existing Sanic services | Own fast server; FastAPI has far more help |
| **Falcon** | Lean Python APIs | Few dependencies and long life | Small and stable; more to write than in FastAPI |
| **BlackSheep** | Python APIs | You come from ASP.NET | Familiar for .NET people and fast; few users |
| **Quart** | Async version of Flask | A Flask app needs WebSockets | Keeps Flask code; for new work FastAPI |
| **aiohttp** | Python services that call many others | Client and server in one async library | Good client; as a server FastAPI is easier |
| **Tornado** | Existing live Python apps | Only when it already runs | Early async server; FastAPI for new work |
| **Pyramid** | Existing Python apps | Only when it already runs | Grows from small to large; Django and Flask have more people |
| **Bottle** | Very small tools, devices | One file must be enough | No other package needed; Flask for more |
| **Robyn** | Fast Python APIs | Trying something new | Rust inside for speed; young |
| **Frappe Framework** | Business apps near ERPNext | Forms, rights and lists are the main work | Screens come from data descriptions; own way of working |

## 3. PHP

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Symfony** | Large PHP systems | Long life and clear parts matter | More order than Laravel; Laravel is quicker |
| **Slim** | Small PHP APIs | A few endpoints on PHP hosting | Little code; Laravel for whole apps |
| **CodeIgniter** | PHP apps on cheap hosting | Small server and simple needs | Light and easy; Laravel has far more parts |
| **CakePHP** | Existing Cake apps | Only when it already runs | Quick by rules; Laravel has more people |
| **Yii 2** | Existing Yii apps | Only when it already runs | Good generator for lists; Laravel for new work |
| **API Platform** | APIs with Symfony or Laravel | Many similar data endpoints | API and documents from classes; learn its rules first |
| **Phalcon** | Existing PHP apps | Only when it already runs | Fast C extension; harder to host than Laravel |
| **Spiral** | PHP long-running services | PHP must handle live connections | Stays in memory, normal PHP does not; few users |
| **Hyperf** | PHP services in Asia | Very many connections in PHP | Fast coroutines; much help only in Chinese |
| **Lumen** | Only old Laravel services | Until moved to Laravel | Was a smaller, faster Laravel; archived, and Laravel itself does the job |
| **Laminas MVC** | Only old Zend and Laminas systems | Until moved to Mezzio, Laravel or Symfony | Proven in large companies; only security fixes now, so nothing new on it |

## 4. Java / Kotlin / Scala

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Quarkus** | Java services in containers | Start time and memory matter | Starts far quicker than Spring Boot; fewer ready links |
| **Micronaut** | Java services in containers | Same as Quarkus, without Red Hat | Little work at start; smaller community than Quarkus |
| **Ktor** | Kotlin services | The team writes Kotlin | Light and natural for Kotlin; Spring Boot has more parts |
| **Javalin** | Small Java or Kotlin APIs | A few endpoints, no magic | Learned in an hour; Spring Boot for large systems |
| **Vert.x** | Live and busy Java services | Many open connections | Very fast events; harder code than Quarkus |
| **Helidon** | Oracle style Java services | The company uses Oracle | Light and supported by Oracle; Quarkus is better known |
| **Dropwizard** | Java APIs with few parts | Existing services | Proven and plain; Spring Boot or Quarkus for new work |
| **Jooby** | Small Java and Kotlin APIs | You want less than Spring | Fast and small; few users |
| **http4k** | Kotlin services | Easy testing is the main wish | Everything is a function; Ktor is better known |
| **Play Framework** | Scala and Java web apps | Existing Play apps | Reloads while you write; few new users |
| **Grails** | Groovy web apps | Existing Grails apps | Quick by rules on top of Spring; few developers |
| **Apache Pekko HTTP** | Scala services | You use Pekko already | Strong with streams; free follower of Akka |
| **http4s** | Scala services | The team writes functional Scala | Very exact types; hard to learn |
| **ZIO HTTP** | Scala services | The team uses ZIO | Fits ZIO; not without it |
| **Spark (Java)** | Only old small Java services | Until you have moved away | Was the easiest Java start; no change since 2022, Javalin feels the same and is alive |

## 5. Go

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Go standard library (net/http)** | Go services | Small and middle APIs | Nothing to install and never goes out of date; Gin saves typing |
| **Gin** | Go APIs | You want the best-known Go framework | Most examples in Go; the standard library is enough for small ones |
| **Echo** | Go APIs | You want more checks and order than Gin | Cleaner error handling; smaller community than Gin |
| **Chi** | Go APIs | You want plain Go with better routes | Works with every standard part, Fiber does not |
| **Fiber** | Go APIs | Team comes from Express | Feels like Express and is fast; not compatible with standard Go parts |
| **Huma** | Go APIs with documentation | Others use your API | OpenAPI by itself, Gin needs add-ons |
| **Connect** | Calls between services | gRPC should also work in browsers | Simpler than gRPC and works with it |
| **go-zero** | Many Go services | Large team with generated code | Limits and protection included; much help in Chinese |
| **Kratos** | Many Go services | You want rules for services with gRPC | Clear structure; less known outside Asia |
| **Hertz** | Very busy Go services | You were measured at the limit | Made for huge traffic; Gin is easier |
| **GoFrame** | Whole Go business apps | One framework for everything | Much included; much help in Chinese |
| **Beego** | Existing Beego apps | Only when it already runs | Full set in the old style; Gin or Chi now |
| **Iris** | Go web apps | Existing Iris apps | Many functions; one maintainer |
| **Buffalo** | Existing Buffalo apps | Only when it already runs | Was "Rails for Go"; little activity |
| **Gorilla mux** | Existing Gorilla systems | Only when it already runs | Good routes; Chi or the standard library do the same |
| **Revel** | Only old Go apps | Until you have moved away | Was an early full framework for Go; no change since 2022, use Gin or Chi |
| **PocketBase** | Small apps, prototypes | One person, one server | Backend in one file within minutes; Supabase grows further |

## 6. Rust

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Axum** | Rust APIs | New Rust service | From the Tokio team and fits all its parts; same class as Actix |
| **Actix Web** | Rust APIs | Highest speed or existing Actix | Very mature and fast; Axum is simpler to combine |
| **Loco** | Whole Rust web apps | You want Rails comfort in Rust | Jobs, mail and database included; young |
| **Rocket** | Rust web apps | Friendly start in Rust | Easy to read; releases come slowly |
| **Salvo** | Rust APIs | HTTP/3 and documents built in | More included than Axum; small team |
| **Poem** | Rust APIs | OpenAPI matters | Documents by itself; fewer users than Axum |
| **ntex** | Rust network services | More than HTTP | Flexible; small community |
| **Warp** | Existing Rust services | Only when it already runs | Elegant filters; Axum is the usual choice now |
| **Gotham** | Existing Rust services | Only when it already runs | Early typed router; Axum now |
| **Tide** | Only old Rust services | Until you have moved away | Was easy to read; no release since 2021, use Axum |

## 7. Ruby

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Sinatra** | Small Ruby sites | A few pages or hooks | Ten lines are enough; Rails for whole apps |
| **Hanami** | Ruby apps with clear parts | Rails feels too tied together | Cleaner borders; far fewer add-ons |
| **Roda** | Small fast Ruby apps | Speed and little memory | Lighter than Sinatra with more plugins |
| **Grape** | API in a Ruby app | You add an API to Rails or Rack | Made for versions and checks; Rails alone can do it too |
| **Padrino** | Existing Padrino apps | Only when it already runs | Sinatra with order; Rails has the help |

## 8. C# / F#

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **FastEndpoints** | .NET APIs | Controllers grow too large | One class per request; plain ASP.NET Core needs no extra package |
| **ABP Framework** | Large .NET business systems | Many customers in one system | Users, rights and modules ready; much to learn |
| **Giraffe** | F# web apps | The team writes F# | Natural for F#; not for C# teams |

## 9. Swift, Dart, Elixir, Erlang, Gleam

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Vapor** | Swift servers | iPhone team writes the server too | Best known Swift server; Node or Go has more help |
| **Hummingbird** | Small Swift services | Less than Vapor is enough | Light; small community |
| **Serverpod** | Backend for Flutter | One Dart team does all | Client code is made for you; read its licence |
| **Dart Frog** | Small backend for Flutter | A few endpoints in Dart | Simple; Serverpod brings more |
| **Shelf** | Dart servers | You build your own base | From the Dart team; bare |
| **Phoenix** | Chat, live dashboards, many users | Very many live connections | Holds more live users per server than Node; fewer developers |
| **Ash** | Business apps on Phoenix | Many data types with rights | Describes instead of coding; learn Elixir first |
| **Plug** | Small Elixir services | Phoenix is too much | The base of Phoenix; bare |
| **Cowboy** | Erlang and Elixir servers | You write Erlang | Very stable; used under Phoenix |
| **Wisp** | Gleam web apps | You chose Gleam | The usual Gleam way; very young |

## 10. C++

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Drogon** | C++ servers | The logic must be in C++ | Most complete C++ web framework; Go or Rust is safer |
| **userver** | Large C++ services | Hundreds of services in C++ | Async with databases included; heavy |
| **Crow** | API in a C++ program | A few endpoints | Easy like Flask; few functions |
| **cpp-httplib** | C++ tools | One small server or client | One file; not for heavy traffic |
| **Oat++** | Existing Oat++ services | Only when it already runs | Small memory; Drogon is more active |
| **Pistache** | Existing C++ services | Only when it already runs | Clean REST style; Drogon has more |

## 11. Other Languages

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Ring** | Clojure web apps | Every Clojure web app | The common base all parts fit on |
| **Reitit** | Clojure APIs | Routes with data checks | Checks and documents from data; on top of Ring |
| **Servant** | Haskell APIs | The team writes Haskell | Types describe the API, so client and documents come free |
| **Yesod** | Haskell web apps | The team writes Haskell | Finds broken links while building; heavy |
| **Dream** | OCaml web apps | The team writes OCaml | Simple and complete; few users |
| **Mojolicious** | Perl web apps | Perl systems must live on | Modern Perl without other packages |
| **Kemal** | Crystal web apps | You chose Crystal | Like Sinatra and fast; few users |
| **OpenResty** | Inside the web server | Rules must run before the app | Very fast at the door; not for business logic |
| **Plumber** | R models | A statistics model must answer other programs | No rewrite in Python; one request at a time |
