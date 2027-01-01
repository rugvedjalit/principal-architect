# Where, when and why: web-ui-tools

One row for each tool in [`../web-ui-tools.md`](../web-ui-tools.md), which has the use, the price and the licence.

## 1. Screen Libraries and Web Frameworks

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Svelte** | Parts of web screens | You want small, quick screens | Less code than React; use it through SvelteKit for whole apps |
| **React Router (Remix)** | React apps | You want server data without Next.js | Closer to plain web forms, can run anywhere; Next.js has more around it |
| **TanStack Start** | React apps | Strong typing from server to screen | Safer links and data than Next.js; younger |
| **Astro** | Websites, blogs, documents | Pages are mostly text and pictures | Sends almost no JavaScript, Next.js sends more; not for apps |
| **SolidJS** | Very fast screens | React was measured too slow | Updates only what changed; few ready parts |
| **Qwik** | Public landing pages | First view on slow phones decides sales | Loads code only when touched; unusual to learn |
| **Preact** | Widgets on other sites | Download must be tiny | Nearly React at a fraction of the size; some packages fail |
| **Lit** | Parts for many different sites | Teams use different frameworks | Works everywhere, React parts do not; not a whole framework |
| **Alpine.js** | Server-made pages | Menus, tabs, small forms | No build step; React is too much for this |
| **Hotwire (Turbo, Stimulus)** | Rails, Laravel, Django pages | You want app feeling without an API | Much less code than React; rich editors are harder |
| **Livewire** | Laravel apps | PHP team, staff screens | Live screens in PHP only; each click asks the server |
| **Inertia.js** | Laravel, Rails, Django with React or Vue | Modern screens, one team, no phone app | No API to build; a phone app needs one |
| **Blazor** | Company web apps | Only C# people | No JavaScript needed; first load is larger than React |
| **Vaadin** | Company web apps in Java | Only Java people, many forms | Screens in Java with good tables; not for public sites |
| **Ember.js** | Existing Ember apps | Only when it already runs | Strong rules and careful updates; React has the people |
| **Gatsby** | Existing Gatsby sites | Only when it already runs | Many data plugins; Astro is quicker and alive |
| **AngularJS** | Only old sites | Move now, no security fixes since 2022 | Not better any more; use Angular, React or Vue |
| **jQuery** | Existing sites, WordPress | A plugin needs it | Small help for old pages; browsers can do it today |
| **Create React App** | Only old React projects | At the next larger change | Not better any more: ended by the React team; Vite is quicker and alive |
| **Docusaurus** | Product documentation | Versions and search for documents | Versions ready, VitePress has none built in |
| **VitePress** | Small documentation | Fast pages, Vue knowledge | Lighter and quicker than Docusaurus; but old versions of the documents and large menus need own work |
| **Eleventy (Build Awesome)** | Simple static sites | You want plain HTML and full control | No framework sent to the visitor; Astro has more parts |
| **Jekyll** | GitHub Pages sites | Existing Jekyll site | GitHub builds it for you; slow when large |

## 2. Ready Screen Parts (Component Libraries)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **MUI (Material UI)** | Staff systems in React | Many forms and dates, quick start | Largest React set; the look is Google's |
| **Ant Design** | Data-heavy staff systems | Large tables, filters, forms | Strongest free tables and forms; hard to restyle |
| **Mantine** | React apps of any kind | You want complete parts that are easy to change | More included than Chakra and lighter look than Ant |
| **Chakra UI** | React apps with own colours | Small team, friendly styling | Easy to style; fewer data parts than MUI |
| **Radix UI** | Base of your own design | A designer gives the look | Keyboard and screen readers solved; no styles at all |
| **Base UI** | Base of your own design | New design system | Newer base by people of Radix and MUI; younger |
| **React Aria** | Strict accessibility, many languages | Law or customers demand it | Best tested with screen readers; most work to style |
| **Headless UI** | Tailwind pages | A few menus and dialogs | Small and simple; Radix has more parts |
| **HeroUI** | Customer apps in React | Good looks at once | Beautiful defaults; fewer data parts than MUI |
| **daisyUI** | Any page with Tailwind | No React, or server-made pages | Gives Tailwind ready buttons and forms with class names only, so it works with any framework; menus that need script are your work |
| **Flowbite** | Server-made pages with Tailwind | You also need menus and dialogs to work | Brings small scripts, daisyUI does not |
| **Bootstrap** | Staff pages, server-made pages | Nobody is a designer | Nearly every web developer knows it and it looks tidy without a designer; many sites look the same, Tailwind is freer |
| **Bulma** | Simple pages | Only CSS wanted | Easy class names; no menus or dialogs in script |
| **Fluent UI** | Apps in Teams and Microsoft 365 | It should look like Microsoft | Same parts as Office; strange elsewhere |
| **Carbon** | Large company tools | Many products need one look | Very complete rules for large products, tested for accessibility; looks like IBM and is hard to change |
| **Vuetify** | Vue business apps | Complete set for Vue | Largest set of ready parts for Vue; it looks like Google, Element Plus is stronger for data tables |
| **Quasar** | Vue app for web, phone and desktop | One small team, all platforms | One code for all; its own way of building |
| **PrimeVue / PrimeReact / PrimeNG** | Data-heavy business apps | You accept the licence key | Very many parts for three frameworks; free rivals: Ant Design, Element Plus, Angular Material |
| **Element Plus** | Vue staff systems | Tables and forms in Vue | Strong data parts for free; help partly in Chinese |
| **Nuxt UI** | Nuxt apps | You use Nuxt and Tailwind | Made for Nuxt; little reason elsewhere |
| **Angular Material** | Angular apps | You use Angular | Updated together with Angular; Google look |
| **Storybook** | Shared design of several teams | More than about 20 own parts | See each part alone; too much for one small app |
| **Syncfusion / Telerik / DevExpress** | Large .NET and web business apps | Paid support and reports are required | More finished than free sets; price per developer |

## 3. Styling

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Sass** | Existing style files | The project already uses it | Variables and nesting before CSS had them; now often not needed |
| **UnoCSS** | Tailwind-like styling | You need own rules or very fast builds | More flexible than Tailwind; less help |
| **vanilla-extract** | Design systems in TypeScript | Styles must be typed | Errors show while building and no cost in the browser |
| **Emotion** | Apps with MUI | MUI brings it along | Styles beside the code; slower than CSS files |
| **styled-components** | Existing React apps | Only when it already runs | Was the favourite; no new functions come |

## 4. Data, State and Forms on the Screen

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **TanStack Query** | Screens that load data | More than two or three lists from an API | Loading, retry and refresh solved; Redux is not made for this |
| **SWR** | Small React apps | Simple loading only | Smaller than TanStack Query; fewer functions for saving |
| **Redux Toolkit** | Large React apps | Many people change the same state | Every change can be followed; much for small apps |
| **Zustand** | React apps | Some state is shared by several screens | A few lines instead of Redux; fewer rules |
| **Jotai** | React apps | State of many small independent pieces | Updates only what uses a piece; Zustand is easier to grasp |
| **MobX** | Apps with rich objects | Editors and planners | Little code for complex objects; changes are less visible |
| **Pinia** | Vue apps | State shared by screens | Official and simple; no real rival in Vue |
| **Recoil** | Only old React apps | Until you have moved away | Was early with small pieces of state; archived, Jotai works nearly the same |
| **XState** | Order flows, wizards, devices | Many steps and forbidden ways | Impossible states cannot happen; too much for a form |
| **RxJS** | Angular, live data | Many events must be combined | Strong for streams; hard for beginners |
| **React Hook Form** | React forms | More than a few fields | Fast and little code; with Zod the checks are shared |
| **Zod** | Forms, APIs, settings in TypeScript | Data comes from outside | One rule gives check and type; most tools know it |
| **Valibot** | Same as Zod | Code must be tiny | Only used parts are sent; fewer tools know it |
| **i18next** | Apps in several languages | Two or more languages | Works with every framework and knows plurals |

## 5. Tables, Charts, Editors and Movement

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **TanStack Table** | Tables with your own look | Design matters and you write the HTML | No fixed look; AG Grid is ready at once |
| **AG Grid** | Excel-like work | Thousands of rows, editing in cells | Fastest complete grid; best functions are paid |
| **Apache ECharts** | Dashboards | Many chart kinds or much data | More kinds than Chart.js for free; larger download |
| **Chart.js** | Simple dashboards | Bars, lines and pies | Learned in minutes; ECharts for more |
| **Recharts** | React dashboards | Normal business charts | Feels like React; slow with very much data |
| **ApexCharts** | Business dashboards | Your company fits the free limits | Nice out of the box; licence, so ECharts is safer |
| **D3** | Special pictures of data | No ready chart fits | Can draw anything; weeks of learning |
| **Plotly.js** | Science | Zoom, 3D, same charts as in Python | Has scientific and 3D charts that Chart.js lacks and matches Plotly in Python; a large download |
| **Highcharts** | Company reports | Paid support and accessible charts | Very polished, good for screen readers and with support; costs money, ECharts is free |
| **React Flow** | Workflow builders, maps of systems | Users connect boxes | Moving and connecting solved; drawing it yourself takes months |
| **Mermaid** | Documentation | Diagrams should live as text in git | Anyone can change it; you cannot place boxes exactly |
| **FullCalendar** | Bookings, staff plans | Day, week and month views | Drag and drop ready; rooms view is paid |
| **Tiptap** | Text editor in your app | Users write formatted text | Easy to extend; Lexical needs more own work |
| **Lexical** | Large custom editors | Speed and full control | Fast even with very long texts and fully under your control; few ready parts, Tiptap is quicker to start |
| **CKEditor** | Contracts, publishing | Track changes and Word export | More office functions than Tiptap; paid for closed products |
| **Monaco Editor** | Code or SQL in the browser | Desktop users | The same editor as in VS Code with suggestions and errors; too heavy for phones, use CodeMirror there |
| **CodeMirror** | Code in the browser | Phones, or small size | Much lighter than Monaco; you choose the parts |
| **Motion (Framer Motion)** | Moving parts in apps | Screens change smoothly | Easy in React; CSS is enough for simple fades |
| **GSAP** | Marketing pages | Long exact movements | Strongest time control; not needed in staff apps |
| **Lottie** | Small pictures that move | A designer makes them | Exactly as designed and sharp; keep them small |
| **Lucide** | Icons in any app | You need simple icons | Even style and only used icons are sent |

## 6. Build Tools and Package Managers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Vite** | Every web screen project | New project | Starts at once where webpack makes you wait, and most frameworks use it; there is little reason to choose another |
| **webpack** | Existing builds | Only when it already runs | Can do everything; slow and hard to set |
| **Rspack** | Large webpack projects | The build takes minutes | Keeps most webpack settings and is much faster |
| **esbuild** | Libraries, server code | Quick build without plugins | Very fast and simple; Vite for whole apps |
| **Rolldown** | Inside Vite | You build tools | One fast engine for Vite; rarely used directly |
| **Parcel** | Small sites | No settings wanted | Works without a settings file; Vite has more add-ons, guides and users |
| **pnpm** | Node projects | Several projects or little disk space | Saves space and finds hidden mistakes; npm needs no install |
| **Yarn** | Existing Yarn projects | Only when it already runs | Strict modes for big projects; pnpm is easier |
| **Turborepo** | Several apps in one repository | Builds repeat the same work | Small and quick to add; Nx can do more |
| **Nx** | Many apps in one repository | Large teams | Builds and tests only what a change touches, and can create code; more to learn than Turborepo |
