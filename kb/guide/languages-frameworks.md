# Where, when and why: languages-frameworks

One row for each tool in [`../languages-frameworks.md`](../languages-frameworks.md), which has the use, the price and the licence.

## 1. Languages & Runtimes

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Node.js (TypeScript)** | Web servers, APIs, tools | The team writes the screens in JavaScript too | One language for everything and the largest choice of packages; Python is better for data work |
| **Bun** | Development tools, small fast services | Fast installs and starts matter and your packages were tested | Faster and more built in than Node.js; Node.js is the safer long-term base |
| **Deno** | Only in projects already built on it | Until the move to Node.js or Bun | Safe by default and TypeScript built in; but its makers stop developing it, so Node.js is the safe choice |
| **Python** | Data, AI, staff systems, automation | The work is about data or AI, or Django fits | Best libraries for data and AI, easy to read; slower than Go or Java |
| **Java (OpenJDK)** | Banks, insurance, large companies | The system must live ten years with many developers | Very stable and many trained people; more code than Python or Node |
| **Go** | Network services, tools, gateways | Many connections, small servers, one file to install | Simple and small; fewer ready web parts than Node or PHP |
| **.NET (C#)** | Companies with Microsoft systems | Windows login, Office and SQL Server are in use | First-class tools and long support; same class as Java |
| **PHP** | Websites, shops, low-cost hosting | The budget allows only shared hosting, or Laravel fits | Runs nearly everywhere for little money; weaker for live connections |
| **Ruby** | Web products with Rails | A small team wants to show something soon | Very little code; harder to hire than Node or PHP |
| **Rust** | Engines, devices, very busy services | Speed and memory safety were proven to matter | As fast as C++ and far safer; slow to learn and write |

## 2. Server Frameworks: First Choices

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Django** | Staff systems, records, schools, clinics | You need login and admin pages in the first week | Admin is ready, FastAPI and Express have none |
| **FastAPI** | APIs and AI services in Python | Another program or screen calls it | Documentation by itself and async; Django gives more for whole apps |
| **NestJS** | Large TypeScript servers | Several developers need one order | Clear structure, Express has none; more code than Fastify |
| **Fastify** | TypeScript APIs | Small team, clear API | Faster and safer checks than Express, lighter than NestJS |
| **Express** | Small APIs, existing apps | The team knows it or a package needs it | Most examples of all; Fastify is better for new work |
| **Spring Boot** | Large Java systems | Many links to other company systems | A ready part for nearly everything; heavier than Quarkus or Node |
| **Laravel** | Business web apps and shops | One team builds the whole app in PHP | Login, queue, mail and admin add-ons ready; quicker than plain PHP or Symfony |
| **Ruby on Rails** | New web products | Few people, much to build | Everything included and proven; needs Ruby people |
| **ASP.NET Core** | Company apps and APIs | The company works with Microsoft | Fast and supported for years; no reason to change language only for it |

## 3. Web Screens

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **React** | App-like web screens | Many parts, large market for developers | Largest choice of ready parts and people; Vue is easier to learn |
| **Next.js** | Public sites with app pages | Google must find the pages and users log in too | Server-made pages for React; plain React with Vite is simpler for staff tools |
| **Vue** | App-like web screens | Small team, or screens added to an existing site | Gentler than React; fewer ready parts |
| **Nuxt** | Public sites with Vue | Google must find the pages | Does for Vue what Next.js does for React |
| **SvelteKit** | Public apps for weak phones | Small download matters | Less code sent than React; fewer ready parts and people |
| **Angular** | Large companies | Many developers need one fixed way | Forms, routing and tests come together, React leaves it to you; more to learn |
| **htmx** | Server-made pages (Django, Laravel, Rails) | Screens are lists and forms | No separate frontend to build; React for rich editors and maps |
| **Tailwind CSS** | Any web screen | Own look without a style expert | Quicker and more even than own CSS files; HTML gets long |
| **shadcn/ui** | React apps with Tailwind | You want nice parts that you can change fully | The code is yours, unlike MUI; updates are your work |

## 4. Mobile & Desktop Apps

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PWA (installable web app)** | Phones of customers and staff | One app for all phones without store | No store fee or check and one code base; weaker on iPhone than a store app |
| **Flutter** | Store apps for Android and iPhone | New app, no web team yet | Looks the same everywhere and smooth; React Native fits React teams better |
| **React Native (Expo)** | Store apps | The team knows React | Shares knowledge with the web app; Flutter gives a more even look |
| **Kotlin (Android)** | Android only | Scanners, kiosk, deep device use | Full access to the phone; twice the work if iPhone is needed too |
| **Swift (iOS)** | iPhone only | Deep Apple functions or best feel | Full access to the iPhone; twice the work if Android is needed too |
| **Tauri** | Small desktop programs | Download size and memory matter | Much smaller than Electron; looks may differ per system |
| **Electron** | Desktop programs made from web screens | Same look on Windows, Mac and Linux is a must | Proven by many large programs; heavier than Tauri |

## 5. Ready-Made Admin, Forms & Low-Code *(Check Here Before Building Staff Screens)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Directus** | Staff screens over an existing SQL database | Data is there, screens are missing | Keeps your own tables, Strapi makes its own; read the licence |
| **Appsmith** | Internal tools | Staff need forms and lists this week | Open licence and links to many databases; not for customers |
| **NocoDB** | Team lists instead of Excel | People share one table | Looks like Airtable on your own database; not open source any more |
| **Strapi** | Content for websites and apps | Editors write, developers build the site | Easy editor screens; WordPress is simpler when no developer is there |
| **Metabase** | Reports for managers | People ask the same questions each week | Charts without SQL; Superset for larger data teams |
| **WordPress** | Company sites, blogs, small shops | The client edits alone | Most themes and helpers; update it every week |
