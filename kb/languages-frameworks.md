# KB: Languages, Frameworks, Web, Mobile & Admin Tools

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain frameworks` — no web search needed.*

Versions and support end dates are not in this table; `lookup_kb.py` adds them from `facts.json`.

## 1. Languages & Runtimes
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Node.js (TypeScript)** | JavaScript runtime | Web APIs and full-stack apps with one language for server and screens | Open Source | **MIT** (pick an LTS version only; check packages before adding them) |
| **Bun** | JavaScript runtime and toolkit | Runs TypeScript directly; package manager, bundler and tests in one fast tool | Open Source | **MIT** (owned by Anthropic; most Node packages work, test yours first; Node.js LTS stays the safer choice for long-lived systems) |
| **Deno** | JavaScript runtime | Existing Deno projects only | Open Source | **MIT** (**ENDING: on 2026-10-09 its makers announced one more year of fixes, then they stop developing it; Deno Deploy closes after six months.** Start nothing new on it, plan the move to Node.js or Bun: https://deno.com/blog/cloudflare) |
| **Python** | Language | Admin-heavy apps, data, AI, automation | Open Source | **PSF (Permissive)** (easy to learn; slower for heavy calculation) |
| **Java (OpenJDK)** | Language / JVM | Large business systems, banks, long-lived software | Open Source | **GPLv2 + Classpath Exception** (fine for your own apps; choose a free build such as Eclipse Temurin) |
| **Go** | Language | Small fast services and network tools; one file to deploy | Open Source | **BSD-3** (fewer ready-made admin screens) |
| **.NET (C#)** | Language / runtime | Business apps, Windows-based organisations; also runs on Linux | Open Source | **MIT** (even-numbered releases are LTS) |
| **PHP** | Language | Low-cost shared hosting, content sites, Laravel apps | Open Source | **PHP License (Permissive)** (old versions are common on cheap hosts; check yours) |
| **Ruby** | Language | Fast product building with Rails | Open Source | **Ruby / BSD-2** (smaller hiring pool in many countries) |
| **Rust** | Language | Speed- or safety-critical parts | Open Source | **MIT / Apache-2.0** (slow to learn; rarely needed for ordinary business apps) |

## 2. Server Frameworks: First Choices
More than 130 others, by language, are in [server-frameworks.md](./server-frameworks.md).

| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Django** | Full framework (Python) | Internal systems and record-keeping apps; **ready-made admin screens, login and migrations** | Open Source | **BSD-3** (best first choice for small teams that need staff screens quickly) |
| **FastAPI** | API framework (Python) | APIs and AI services with automatic documentation | Open Source | **MIT** (you must add login, admin and database parts yourself) |
| **NestJS** | Structured framework (Node) | Larger TypeScript teams that want fixed structure | Open Source | **MIT** (more ceremony than a small app needs) |
| **Fastify** | Light API framework (Node) | Fast TypeScript APIs with input checking | Open Source | **MIT** (no built-in admin or login) |
| **Express** | Minimal web framework (Node) | Simple APIs; most examples online | Open Source | **MIT** (very little built in; security is up to you) |
| **Spring Boot** | Full framework (Java) | Enterprise systems with many integrations | Open Source | **Apache-2.0** (free support window per version is short; plan upgrades) |
| **Laravel** | Full framework (PHP) | Business web apps with login, queues and email included | Open Source | **MIT** (runs on low-cost hosting) |
| **Ruby on Rails** | Full framework (Ruby) | Quick complete web products | Open Source | **MIT** (strong conventions; follow them) |
| **ASP.NET Core** | Full framework (C#) | Business apps and APIs, Microsoft sign-in | Open Source | **MIT** (follows .NET support dates) |

## 3. Web Screens
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **React** | UI library | Interactive apps; the largest choice of parts and developers | Open Source | **MIT** (a library only: add routing and data loading) |
| **Next.js** | React framework | Public sites that need search ranking plus app pages | Open Source | **MIT** (can run on your own server; not needed for staff-only tools) |
| **Vue** | UI framework | Interactive apps, gentle to learn | Open Source | **MIT** |
| **Nuxt** | Vue framework | Public Vue sites with server rendering | Open Source | **MIT** |
| **SvelteKit** | Svelte framework | Small, fast pages for weak phones and networks | Open Source | **MIT** (fewer ready-made parts) |
| **Angular** | Full UI framework | Large organisations wanting one fixed way | Open Source | **MIT** (new major version about twice a year) |
| **htmx** | HTML extension | Server-made pages with light interaction; little JavaScript | Open Source | **0BSD** (pairs well with Django, Laravel, Rails; not for offline apps) |
| **Tailwind CSS** | Styling toolkit | Consistent styling without writing CSS files | Open Source | **MIT** |
| **shadcn/ui** | React components | Accessible ready-made parts copied into your code | Open Source | **MIT** (you own and maintain the copied code) |

## 4. Mobile & Desktop Apps
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PWA (installable web app)** | Web app on the home screen | One app for all phones, no app store, can work offline | Standard (Free) | No licence (first choice before a store app; iPhone limits on background work and push; needs https) |
| **Flutter** | Cross-platform app toolkit | One code base for Android and iPhone | Open Source | **BSD-3** (uses the Dart language) |
| **React Native (Expo)** | Cross-platform app toolkit | Store apps by a React team | Open Source + Paid Cloud | **MIT** (paid build service is optional) |
| **Kotlin (Android)** | Native Android | Deep device features, scanners, kiosk devices | Open Source | **Apache-2.0** (Google Play has a one-time developer fee) |
| **Swift (iOS)** | Native iPhone / iPad | Deep Apple features | Open Source | **Apache-2.0** (needs a Mac and a yearly Apple developer fee) |
| **Tauri** | Desktop app toolkit | Small desktop apps from web screens | Open Source | **MIT / Apache-2.0** (uses the system browser; test on each system) |
| **Electron** | Desktop app toolkit | Desktop apps from web screens with the same look everywhere | Open Source | **MIT** (large downloads; update often for security) |

## 5. Ready-Made Admin, Forms & Low-Code *(Check Here Before Building Staff Screens)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Directus** | Data admin and API on your SQL database | Staff screens and API over existing tables | Source-Available + Cloud | **⚠️ Monospace Sustainable Core License** (not open source; read the limits before business use) |
| **Appsmith** | Internal-tool builder | Dashboards and forms over databases and APIs | Open Source + Paid | **Apache-2.0** (not for public customer-facing apps) |
| **NocoDB** | Spreadsheet-style database | Simple shared tables instead of a custom app | Source-Available + Cloud | **⚠️ Sustainable Use License** (since 2026; not open source; internal use is allowed, reselling is not) |
| **Strapi** | Content management (Node) | Content and API for websites and apps | Open Source + Paid | **MIT core** (some features need a paid licence) |
| **Metabase** | Reports and dashboards | Charts for managers without custom code | Open Source + Paid | **⚠️ AGPLv3** (normal internal use is fine; embedding needs review) |
| **WordPress** | Website and content system | Information sites, blogs, small shops | Open Source | **⚠️ GPLv2** (plugins are the main security risk; update weekly) |
