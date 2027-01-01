# KB: Testing, Code Quality and Security Checks

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain testing -q <word>` — no web search needed.*

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Whole App in a Real Browser or Phone
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Playwright** | Browser tests (JavaScript, Python, Java, .NET) | The usual first choice: Chrome, Firefox and Safari engine | Open Source | **Apache-2.0** (test the main paths, not every button) |
| **Cypress** | Browser tests (JavaScript) | Friendly test window for web teams | Open Source + Paid Cloud | **MIT** (weaker with several tabs and sites; the dashboard is paid) |
| **Selenium** | Browser tests (all languages) | Old browsers, large existing test sets | Open Source | **Apache-2.0** (slower to write and easier to break) |
| **WebdriverIO** | Browser and phone tests (Node) | Web and mobile with one tool | Open Source | **MIT** (more set-up than Playwright) |
| **Puppeteer** | Controls Chrome (Node) | Screenshots, PDF, small jobs | Open Source | **Apache-2.0** (a remote control, not a test tool) |
| **Appium** | Phone app tests | Real Android and iPhone apps | Open Source | **Apache-2.0** (slow and much set-up) |
| **Maestro** | Phone app tests in simple files | Quick main-path tests for mobile apps | Open Source + Paid Cloud | **Apache-2.0** (less control than Appium) |
| **Detox** | Phone app tests (React Native) | React Native apps | Open Source | **MIT** (React Native only) |
| **Protractor** | Browser tests for Angular | None: move away | Open Source | **MIT** (**STOPPED: ended in 2023**; use Playwright) |
| **BrowserStack / Sauce Labs / TestMu AI (was LambdaTest)** | Rented phones and browsers | Testing on many real devices | Paid | Proprietary (monthly price per tester) |

## 2. Tests of Single Parts
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Vitest** | Unit tests (JavaScript, TypeScript) | Projects that use Vite, and new Node projects | Open Source | **MIT** (JavaScript only) |
| **Jest** | Unit tests (JavaScript) | React Native and existing projects | Open Source | **MIT** (slower than Vitest) |
| **Mocha** | Unit tests (Node) | Existing projects | Open Source | **MIT** (bring your own checks) |
| **Testing Library** | Screen part tests (React, Vue, Angular, Svelte) | Tests that act like a user | Open Source | **MIT** (runs inside Vitest or Jest) |
| **pytest** | Tests (Python) | The usual choice in Python | Open Source | **MIT** (agree on where shared set-up lives) |
| **Hypothesis** | Finds odd inputs (Python) | Money, date and import rules | Open Source | **MPL-2.0** (add it to pytest for hard rules) |
| **JUnit** | Unit tests (Java, Kotlin) | The usual choice in Java | Open Source | **⚠️ EPL-2.0** (fine for use in tests) |
| **Mockito** | Stand-ins for tests (Java) | Java unit tests | Open Source | **MIT** (do not replace everything by stand-ins) |
| **xUnit.net** | Unit tests (.NET) | The usual choice in .NET | Open Source | **Apache-2.0** (versions 2 and 3 differ) |
| **NUnit** | Unit tests (.NET) | Existing .NET projects | Open Source | **MIT** (same job as xUnit) |
| **PHPUnit** | Tests (PHP) | The base of PHP testing | Open Source | **BSD-3** (follow the PHP version) |
| **Pest** | Tests in short style (PHP) | Laravel projects | Open Source | **MIT** (built on PHPUnit) |
| **RSpec** | Tests (Ruby) | Ruby and Rails projects | Open Source | **MIT** (Rails also brings its own simple tests) |
| **Testify** | Checks for Go tests | Shorter Go tests | Open Source | **MIT** (Go's own test tool is often enough) |
| **Testcontainers** | Real databases inside tests | Testing with a real PostgreSQL, Redis or Kafka | Open Source | **MIT** (needs Docker where the tests run) |
| **Mock Service Worker** | Plays the API in tests | Screen tests without the server | Open Source | **MIT** (keep the answers like the real API) |
| **WireMock** | Plays outside services | Testing payment or bank partners without calling them | Open Source | **Apache-2.0** (the real test system must still be tried) |
| **Pact** | Contract tests between services | Several teams with separate services | Open Source | **MIT** (too much for one app) |
| **Cucumber** | Tests in plain sentences | When business people really read the tests | Open Source | **MIT** (extra layer that often only developers read) |

## 3. Load Tests
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **k6** | Load tests in JavaScript | Proving the planned number of users | Open Source | **⚠️ AGPL-3.0** (only a tool: your code is not affected; test a copy, never the live system without a yes) |
| **Locust** | Load tests in Python | Python teams, complex user behaviour | Open Source | **MIT** (needs more machines than k6 for the same load) |
| **Apache JMeter** | Load tests with a desktop program | Many protocols, existing test plans | Open Source | **Apache-2.0** (old-style screens and heavy files) |
| **Gatling** | Load tests (Java, Kotlin, Scala, JavaScript) | Large tests with good reports | Open Source + Paid | **Apache-2.0** (running from many places is paid) |
| **Artillery** | Load tests (Node) | Simple files, also with Playwright | Open Source | **MPL-2.0** (cloud runs cost money at the provider) |
| **Vegeta** | Small load tool | Steady load on one address | Open Source | **MIT** (one address at a time, no user paths) |

## 4. Try the API
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Bruno** | API client, files stay in the project | Teams that keep API calls in git | Open Source + Paid | **MIT** core (some features are paid) |
| **Postman** | API client | Widely known, sharing with partners | Free Tier + Paid | Proprietary (keeps data in its cloud: never store live keys there) |
| **Insomnia** | API client from Kong | REST, GraphQL and gRPC calls | Open Source + Paid Cloud | **Apache-2.0** (check where your data is stored) |
| **Hoppscotch** | API client in the browser | Quick calls without installing | Open Source + Paid Cloud | **MIT** (own server possible) |
| **Swagger UI** | API pages from OpenAPI | Trying and reading your API | Open Source | **Apache-2.0** (do not show private APIs to everyone) |
| **Scalar** | Modern API pages from OpenAPI | Good-looking API documentation | Open Source + Paid Cloud | **MIT** (younger than Swagger UI) |
| **Redocly (Redoc)** | API pages from OpenAPI | Long public API documentation | Open Source + Paid | **MIT** (trying calls is in the paid version) |
| **Schemathesis** | Tests an API from its description | Finding crashes that nobody thought of | Open Source | **MIT** (run it on a test system) |

## 5. Clean Code
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **ESLint** | Code checks (JavaScript, TypeScript) | The most rules and add-ons | Open Source | **MIT** (settings take time) |
| **Biome** | Checks and format in one fast tool (JavaScript, TypeScript) | New projects that want little set-up | Open Source | **Apache-2.0** (fewer rules than ESLint) |
| **Oxlint** | Very fast code checks (JavaScript, TypeScript) | Large repositories | Open Source | **MIT** (young: can run beside ESLint) |
| **Prettier** | Code format | One style without discussion | Open Source | **MIT** (not needed together with Biome) |
| **Ruff** | Checks and format (Python) | Replaces several older Python tools | Open Source | **MIT** (still below version 1) |
| **mypy** | Type checks (Python) | Larger Python code | Open Source | **MIT** (slower than Pyright) |
| **Pyright** | Type checks (Python) | Fast checks while typing | Open Source | **MIT** (stricter than mypy in places) |
| **PHPStan** | Code checks (PHP) | Finds mistakes without running the code | Open Source | **MIT** (raise the level step by step) |
| **RuboCop** | Checks and format (Ruby) | Ruby and Rails code | Open Source | **MIT** (agree on the rules once) |
| **golangci-lint** | Many Go checks in one | Go projects | Open Source | **⚠️ GPL-3.0** (only a tool: your code is not affected) |
| **Checkstyle** | Code checks (Java) | Java style rules | Open Source | **⚠️ LGPL-2.1** (only a tool: your code is not affected) |
| **SonarQube** | Code quality server (many languages) | Large teams that want one report for all code | Open Source + Paid | **⚠️ LGPL-3.0 and a source-available licence for some analysers** (checking branches is paid) |

## 6. Find Security Problems Before Launch
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Trivy** | Scans packages, images and settings | One free scanner for most projects | Open Source | **Apache-2.0** (install the exact official release and check its signature) |
| **Grype / Syft** | Scans images and lists all packages | Lists of parts (SBOM) for customers and laws | Open Source | **Apache-2.0** (two tools that belong together) |
| **OSV-Scanner** | Scans packages against Google's open list | Quick check of lock files | Open Source | **Apache-2.0** (packages only) |
| **Semgrep** | Finds dangerous code | Own rules and ready rule sets | Open Source + Paid | **⚠️ LGPL-2.1** (better rules and reports are paid) |
| **CodeQL** | Finds dangerous code (GitHub) | Public repositories on GitHub | Free Tier + Paid | Own licence (free for open source; private code needs a paid GitHub plan) |
| **Bandit** | Finds dangerous code (Python) | Python projects | Open Source | **Apache-2.0** (simple patterns only) |
| **Gitleaks** | Finds passwords in code | Every project, before each commit | Open Source | **MIT** (change a leaked key at once: deleting it is not enough) |
| **TruffleHog** | Finds and tests leaked keys | Searching old history | Open Source + Paid | **⚠️ AGPL-3.0** (only a tool: your code is not affected) |
| **ZAP** | Attacks a test copy of your site | A first security test without cost | Open Source | **Apache-2.0** (only on systems you own; does not replace an expert) |
| **Nuclei** | Checks for known holes | Servers and sites you own | Open Source | **MIT** (only with written permission) |
| **Burp Suite** | Security test workbench | Security experts | Free Tier + Paid | Proprietary (the scanner is paid) |
| **Snyk** | Scans code, packages and images | Companies that want one paid service | Free Tier + Paid | Proprietary (limits in the free plan) |
| **Renovate** | Update requests for packages | All languages and code hosts | Open Source | **⚠️ AGPL-3.0** (only a tool: your code is not affected) |
| **Dependabot** | Update requests for packages (GitHub) | Projects on GitHub, nothing to install | Open Source | **MIT** (GitHub only) |
| **Cosign** | Signs images and files | Proving that a release is yours | Open Source | **Apache-2.0** (needed only when others install your software) |

## 7. Accessibility and Speed
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **axe-core** | Accessibility checks | Every public site: run it inside Playwright | Open Source | **MPL-2.0** (finds about half of the problems: also try keyboard and screen reader) |
| **Lighthouse** | Speed and quality report (Chrome) | Public pages | Open Source | **Apache-2.0** (measure real phones too) |
| **Pa11y** | Accessibility checks from the command line | Many pages at once | Open Source | **⚠️ LGPL-3.0** (only a tool) |
