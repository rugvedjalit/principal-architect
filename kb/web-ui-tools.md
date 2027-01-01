# KB: Web Screens and UI Tools

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain frontend -q <word>` — no web search needed.*

The first choices are in [languages-frameworks.md](./languages-frameworks.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Screen Libraries and Web Frameworks
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Svelte** | Component framework that compiles away | Small, fast screens; SvelteKit adds pages and server | Open Source | **MIT** (fewer developers and parts than React) |
| **React Router (Remix)** | Router and web framework (React) | React apps with server data and forms, without Next.js | Open Source | **MIT** (Remix 2 became React Router 7; new versions of the name Remix are a different project) |
| **TanStack Start** | Full-stack framework (React, Solid) | Fully typed React apps with server functions | Open Source | **MIT** (younger than Next.js) |
| **Astro** | Content-first web framework | Websites, blogs, documentation with very little JavaScript | Open Source | **MIT** (not for app-like staff screens) |
| **SolidJS** | Reactive component library | Very fast screens in React-like style | Open Source | **MIT** (small community and few ready parts) |
| **Qwik** | Resumable web framework | Public pages that must start at once on slow phones | Open Source | **MIT** (small community, own way of thinking) |
| **Preact** | Small React-compatible library | Widgets and pages where every kilobyte counts | Open Source | **MIT** (some React packages do not work) |
| **Lit** | Web components library | Parts that must work in every framework or old site | Open Source | **BSD-3** (parts only: no pages or data layer) |
| **Alpine.js** | Small behaviour library in HTML | Menus, tabs and dialogs on server-made pages | Open Source | **MIT** (not for big screens with much state) |
| **Hotwire (Turbo, Stimulus)** | Server-made pages that update in parts | Rails, Laravel or Django apps without a JavaScript framework | Open Source | **MIT** (works best when the server makes the HTML) |
| **Livewire** | Live screens in PHP (Laravel) | Laravel staff screens without a JavaScript framework | Open Source | **MIT** (every action asks the server: needs a good connection) |
| **Inertia.js** | Bridge from server framework to React, Vue or Svelte | Laravel, Rails or Django with modern screens and no separate API | Open Source | **MIT** (a mobile app will still need an API) |
| **Blazor** | Web screens in C# | .NET teams without JavaScript people | Open Source | **MIT** (first load is large (WebAssembly) or needs a live connection (Server)) |
| **Vaadin** | Web screens in Java | Java teams that build internal business screens | Open Source + Paid | **Apache-2.0** core, some parts are paid; keeps screen state on the server |
| **Ember.js** | Full screen framework | Existing Ember apps | Open Source | **MIT** (few new users) |
| **Gatsby** | Static site framework (React) | Existing Gatsby sites | Open Source | **MIT** (very little activity: use Astro or Next.js for new work) |
| **AngularJS** | Old screen framework | None: move away | Open Source | **MIT** (**STOPPED: no security fixes since January 2022**; move to Angular, React or Vue) |
| **jQuery** | Page helper library | Existing sites and WordPress plugins | Open Source | **MIT** (not needed for new work, browsers do this themselves) |
| **Create React App** | Starter for React | None: move away | Open Source | **MIT** (**STOPPED: the React team ended it in February 2025**; use Vite or Next.js) |
| **Docusaurus** | Documentation site generator (React) | Help and developer documentation with versions | Open Source | **MIT** (made for documentation only) |
| **VitePress** | Documentation site generator (Vue) | Fast, simple documentation | Open Source | **MIT** (fewer ready features than Docusaurus) |
| **Eleventy (Build Awesome)** | Static site generator (Node) | Simple sites without client code | Open Source | **MIT** (you write the templates yourself; being renamed to Build Awesome) |
| **Jekyll** | Static site generator (Ruby) | Existing GitHub Pages sites | Open Source | **MIT** (slow for big sites) |

## 2. Ready Screen Parts (Component Libraries)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **MUI (Material UI)** | Component library (React) | Business screens in Google style; strong date and table parts | Open Source + Paid | **MIT** (core is free, the big table and scheduler features are paid (MUI X)) |
| **Ant Design** | Component library (React) | Data-heavy staff screens with forms and tables | Open Source | **MIT** (strong own look, large download) |
| **Mantine** | Component library (React) | Complete set with hooks, forms, dates and dark mode | Open Source | **MIT** (mostly one main author) |
| **Chakra UI** | Component library (React) | Friendly styling with accessible parts | Open Source | **MIT** (large changes between version 2 and 3) |
| **Radix UI** | Unstyled accessible parts (React) | The base under your own design, and under shadcn/ui | Open Source | **MIT** (you write all styles) |
| **Base UI** | Unstyled accessible parts (React) | Own design systems, from the makers of MUI and Radix | Open Source | **MIT** (younger than Radix) |
| **React Aria** | Accessible behaviour parts (React) | Strict accessibility, many languages and calendars | Open Source | **Apache-2.0** (you write the styles) |
| **Headless UI** | Unstyled parts (React, Vue) | Tailwind projects that need a few menus and dialogs | Open Source | **MIT** (small set of parts) |
| **HeroUI** | Component library on Tailwind (React) | Modern looking customer screens | Open Source + Paid | **Apache-2.0** (free parts plus paid ready pages) |
| **daisyUI** | Style classes for Tailwind (any framework) | Nice looking parts without JavaScript | Open Source | **MIT** (behaviour such as dialogs is up to you) |
| **Flowbite** | Parts for Tailwind (any framework) | Server-made pages with Tailwind | Open Source + Paid | **MIT** (free core, paid blocks) |
| **Bootstrap** | CSS and component kit (any framework) | Staff screens and server-made pages, known by nearly everyone | Open Source | **MIT** (looks standard unless you change it) |
| **Bulma** | CSS framework | Simple pages without JavaScript | Open Source | **MIT** (no behaviour parts) |
| **Fluent UI** | Component library from Microsoft (React, web components) | Apps inside Microsoft 365 or Teams | Open Source | **MIT** (Microsoft look) |
| **Carbon** | Design system from IBM | Large company tools | Open Source | **Apache-2.0** (IBM look, much to learn) |
| **Vuetify** | Component library (Vue) | Complete Material screens in Vue | Open Source | **MIT** (large; big changes between versions) |
| **Quasar** | Vue framework for web, phone and desktop | One Vue code base for all platforms | Open Source | **MIT** (own build tool and ways) |
| **PrimeVue / PrimeReact / PrimeNG** | Component libraries "PrimeUI" (Vue, React, Angular) | Many data parts for business screens | Source-Available + Paid | **⚠️ PrimeUI licence since 2026** (the new versions need a key: free only for small companies, with a yearly check; the old MIT versions get security fixes only) |
| **Element Plus** | Component library (Vue) | Staff screens in Vue | Open Source | **MIT** (part of the help is in Chinese) |
| **Nuxt UI** | Component library (Nuxt, Vue) | Nuxt apps with Tailwind | Open Source | **MIT** (best inside Nuxt) |
| **Angular Material** | Component library (Angular) | Angular business screens | Open Source | **MIT** (Material look) |
| **Storybook** | Workshop for screen parts | Seeing, testing and documenting each part alone | Open Source | **MIT** (one more thing to keep up to date: for teams with a shared design) |
| **Syncfusion / Telerik / DevExpress** | Paid component suites (.NET, web) | Grids, reports and schedulers with paid support | Paid | Proprietary (price per developer; ask before use) |

## 3. Styling
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Sass** | CSS language | Existing style sheets | Open Source | **MIT** (plain CSS and Tailwind now do most of it) |
| **UnoCSS** | Utility CSS engine | Tailwind-like styling with own rules | Open Source | **MIT** (Tailwind has far more help) |
| **vanilla-extract** | Typed CSS in TypeScript | Design systems without run-time cost | Open Source | **MIT** (needs build tool support) |
| **Emotion** | CSS in JavaScript (React) | Existing MUI and Emotion apps | Open Source | **MIT** (slow with React server parts; few changes) |
| **styled-components** | CSS in JavaScript (React) | Existing apps only | Open Source | **MIT** (in maintenance only since 2025: Tailwind or CSS modules for new work) |

## 4. Data, State and Forms on the Screen
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **TanStack Query** | Server data cache (React, Vue, Solid, Svelte) | Loading, refreshing and saving data without own code | Open Source | **MIT** (not for data that lives only on the screen) |
| **SWR** | Server data cache (React) | Simple loading and refreshing | Open Source | **MIT** (fewer features than TanStack Query) |
| **Redux Toolkit** | State library (React) | Large apps with much shared state | Open Source | **MIT** (more code than most apps need) |
| **Zustand** | Small state library (React) | Shared screen state in a few lines | Open Source | **MIT** (agree on rules in bigger teams) |
| **Jotai** | Small state library (React) | State made of many small pieces | Open Source | **MIT** (same authors as Zustand: choose one) |
| **MobX** | Reactive state library | Apps with rich object models | Open Source | **MIT** (hidden updates are harder to follow) |
| **Pinia** | State library (Vue) | The official choice for Vue | Open Source | **MIT** (Vue only) |
| **Recoil** | State library (React) | None: move away | Open Source | **MIT** (**STOPPED: the repository is archived**; use Jotai or Zustand) |
| **XState** | State machines | Screens and processes with many steps and rules | Open Source | **MIT** (too much for simple forms) |
| **RxJS** | Event streams | Angular apps, many live events | Open Source | **Apache-2.0** (hard to learn) |
| **React Hook Form** | Form library (React) | Fast forms with checks | Open Source | **MIT** (React only) |
| **Zod** | Data checks (TypeScript) | One description for form, API and types | Open Source | **MIT** (always check again on the server) |
| **Valibot** | Small data checks (TypeScript) | Like Zod when download size matters | Open Source | **MIT** (smaller community) |
| **i18next** | Translations (any framework) | Apps in several languages | Open Source | **MIT** (plan plurals, dates and right-to-left early) |

## 5. Tables, Charts, Editors and Movement
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **TanStack Table** | Table logic without styles | Own-looking tables with sort, filter and pages | Open Source | **MIT** (you draw everything) |
| **AG Grid** | Data grid | Excel-like grids with very many rows | Open Source + Paid | **MIT** for the community part; grouping, pivot and Excel export are paid |
| **Apache ECharts** | Chart library | Dashboards with many chart types and much data | Open Source | **Apache-2.0** (large; load only the parts you use) |
| **Chart.js** | Chart library | Simple charts quickly | Open Source | **MIT** (basic interaction) |
| **Recharts** | Chart library (React) | Normal business charts in React | Open Source | **MIT** (slow with many thousands of points) |
| **ApexCharts** | Chart library | Good-looking interactive charts | Source-Available + Paid | **⚠️ Own licence** (free only for small companies and personal use: read it before business use) |
| **D3** | Drawing toolkit | Special charts that no library has | Open Source | **ISC (Permissive)** (much code; for experts) |
| **Plotly.js** | Chart library | Scientific and 3D charts, same as Plotly in Python | Open Source | **MIT** (large download) |
| **Highcharts** | Chart library | Polished charts with paid support | Paid | Proprietary (paid for business use) |
| **React Flow** | Flow and node editor (React, Svelte) | Workflow builders and diagrams | Open Source + Paid | **MIT** (core is MIT; paid examples) |
| **Mermaid** | Diagrams from text | Diagrams in documentation | Open Source | **MIT** (little control over the layout) |
| **FullCalendar** | Calendar | Bookings and schedules | Open Source + Paid | **MIT** (core is MIT; the view with rooms or staff is paid) |
| **Tiptap** | Rich text editor | Word-like editing in your app | Open Source + Paid | **MIT** (core is MIT; comments and some live parts are paid) |
| **Lexical** | Rich text editor from Meta | Fast editors built to measure | Open Source | **MIT** (still below version 1: more own work than Tiptap) |
| **CKEditor** | Rich text editor | Full editor with track changes and export | Open Source + Paid | **⚠️ GPL-2.0 or paid** (most closed products need the paid licence) |
| **Monaco Editor** | Code editor of VS Code | Editing code or SQL in the browser | Open Source | **MIT** (large; weak on phones) |
| **CodeMirror** | Code editor | Light code editing, also on phones | Open Source | **MIT** (you put it together from parts; its code moved from GitHub to its own site) |
| **Motion (Framer Motion)** | Movement library (React, Vue, JavaScript) | Smooth transitions | Open Source + Paid | **MIT** (core is MIT; respect "reduce motion" settings) |
| **GSAP** | Movement library | Rich marketing pages | Free | Own free licence (free also for business since 2025, but not open source) |
| **Lottie** | Plays designer animations | Small animations made in After Effects | Open Source | **MIT** (keep files small) |
| **Lucide** | Icon set | One clean icon style | Open Source | **ISC (Permissive)** (no company logos) |

## 6. Build Tools and Package Managers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Vite** | Build tool and development server | The usual choice for web screens | Open Source | **MIT** (needs a current Node.js) |
| **webpack** | Bundler | Existing builds | Open Source | **MIT** (slow and much to set: Vite for new work) |
| **Rspack** | Bundler in Rust | Making an existing webpack build faster | Open Source | **MIT** (younger than webpack) |
| **esbuild** | Very fast bundler | Small libraries and server code | Open Source | **MIT** (still below version 1) |
| **Rolldown** | Bundler in Rust | The engine inside Vite | Open Source | **MIT** (use it through Vite) |
| **Parcel** | Bundler without settings | Small sites | Open Source | **MIT** (smaller community than Vite) |
| **pnpm** | Package manager (Node) | Saves disk space, strict, good for many packages | Open Source | **MIT** (a few old packages expect npm's folder layout) |
| **Yarn** | Package manager (Node) | Existing Yarn projects | Open Source | **BSD-2** (versions 1 and 4 are very different) |
| **Turborepo** | Task runner for many packages (JavaScript) | One repository with several apps | Open Source | **MIT** (not needed for one app) |
| **Nx** | Task runner and build system | Large teams with many projects in one repository | Open Source + Paid Cloud | **MIT** (more to learn than Turborepo) |
