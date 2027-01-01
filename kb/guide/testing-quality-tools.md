# Where, when and why: testing-quality-tools

One row for each tool in [`../testing-quality-tools.md`](../testing-quality-tools.md), which has the use, the price and the licence.

## 1. Whole App in a Real Browser or Phone

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Playwright** | Main paths of web apps | Every web app before launch | Safari, Chrome and Firefox and several tabs, Cypress is weaker there |
| **Cypress** | Web apps of JavaScript teams | Developers like to see tests run | Very clear window; fewer browsers and languages than Playwright |
| **Selenium** | Existing test sets, old browsers | Company standard | Every language and browser; slower and breaks more easily than Playwright |
| **WebdriverIO** | Web and phone together | One tool for both | The same tests for web pages and real phones, Playwright only imitates phones; more set-up |
| **Puppeteer** | Screenshots, PDF, robots | Only Chrome is needed | Light remote control; Playwright for tests |
| **Appium** | Real phone apps | Android and iPhone with one test | Works with any app; slow and hard to set up |
| **Maestro** | Phone apps | A few main paths, quick | Simple text files; Appium can do more |
| **Detox** | React Native apps | Tests in each build | Waits for the app by itself; only React Native |
| **Protractor** | Only old Angular tests | Until the tests are moved | Not better any more: ended in 2023; Playwright is faster and steadier |
| **BrowserStack / Sauce Labs / TestMu AI (was LambdaTest)** | Before launch of public apps | Many phone models matter | No drawer full of phones; monthly price |

## 2. Tests of Single Parts

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Vitest** | Vite and Node projects | New JavaScript project | Uses your Vite settings and is fast; Jest for React Native |
| **Jest** | React Native, existing projects | Already in use | Most guides and best supported in React Native; slower to start than Vitest |
| **Mocha** | Existing Node projects | Only when it already runs | Small and free in style; Vitest brings all in one |
| **Testing Library** | Tests of screen parts | React, Vue, Angular, Svelte | Tests what a person sees, so changes inside do not break it |
| **pytest** | All Python projects | Always | Short tests and many add-ons; better than built-in unittest |
| **Hypothesis** | Money, dates, imports in Python | A mistake is expensive | Tries hundreds of strange values by itself and finds cases nobody wrote down; plain pytest tests only what you think of |
| **JUnit** | All Java projects | Always | The standard in Java: every editor, build tool and server understands it, so there is no need for another |
| **Mockito** | Java unit tests | A test must not call the real thing | Replaces a real service in a test with one line, the easiest way in Java; too many stand-ins make tests worthless |
| **xUnit.net** | .NET projects | New .NET project | Clean separate tests; same class as NUnit |
| **NUnit** | .NET projects | Already in use, many test values | Good when one test runs with many values; does the same job as xUnit.net, so keep what the project has |
| **PHPUnit** | PHP projects | Always in PHP | The base; Pest is a nicer way to write it |
| **Pest** | Laravel projects | New PHP project | Shorter and easier to read than PHPUnit |
| **RSpec** | Ruby projects | Team likes tests as sentences | Tests read like sentences, good as documentation; Minitest is smaller and comes with Ruby |
| **Testify** | Go projects | Go tests are long | Shorter checks; otherwise use Go alone |
| **Testcontainers** | Tests with a database | Rules live in SQL | Real database instead of a false one; needs Docker |
| **Mock Service Worker** | Tests of web screens | The API is not ready or must fail on purpose | Same stand-in for tests and development |
| **WireMock** | Tests with partner systems | Bank or payment must be played | Can play errors and slowness; any language |
| **Pact** | Several teams with services | Changes break other teams | Finds breaks before release; not for one app |
| **Cucumber** | Insurance, banks, government | Business people really write or read the tests | Shared language; otherwise extra work |

## 3. Load Tests

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **k6** | APIs and websites | Before launch, with planned users | Light and made for build servers; JMeter is heavier |
| **Locust** | APIs, Python teams | Users follow complex paths | Plain Python; needs more machines than k6 |
| **Apache JMeter** | Old protocols, existing plans | Database, mail or FTP load | Knows databases, mail and FTP, k6 is mainly for the web; its files are clumsy to keep in git |
| **Gatling** | Large load tests | Java teams, good reports | Many users per machine and nice reports |
| **Artillery** | Node teams | Load with real browsers | Uses Playwright scripts; k6 is lighter |
| **Vegeta** | One address | Quick steady load | One command sends a steady load to one address; for users who click through several pages use k6 |

## 4. Try the API

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Bruno** | Developer computer | API calls should live in git | No cloud needed, Postman keeps data in its own |
| **Postman** | Developers and partners | Partners expect it | Best known and rich; data in its cloud |
| **Insomnia** | Developer computer | REST, GraphQL and gRPC | Cleaner screen than Postman; look where your requests are stored, Bruno keeps them only in files |
| **Hoppscotch** | Browser | Quick try, own server | Opens in the browser, nothing to install, and can run on your server; Postman has more functions |
| **Swagger UI** | API for developers | You have OpenAPI | Free, known by every developer and lets them try calls; Scalar looks better |
| **Scalar** | API for developers | The page should look good | Nicer and with a test client; younger |
| **Redocly (Redoc)** | Public API documents | Long descriptions | Long documents are easier to read than in Swagger UI; trying calls is only in the paid version |
| **Schemathesis** | APIs with OpenAPI | Before launch | Makes hundreds of strange requests from your API description and finds crashes; run it on a test system, never on live data |

## 5. Clean Code

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **ESLint** | JavaScript projects | Special rules or frameworks | Has the most rules and add-ons for every framework; slower than Biome and more to set |
| **Biome** | New JavaScript projects | Little set-up | One fast tool instead of ESLint and Prettier; fewer rules |
| **Oxlint** | Large JavaScript code | ESLint takes too long | Checks large code in seconds where ESLint needs minutes; fewer rules, so some teams run both |
| **Prettier** | Any web project | More than one person writes | Ends discussions; Biome does it faster |
| **Ruff** | All Python projects | Always | One fast tool instead of Black, isort and Flake8 |
| **mypy** | Larger Python code | Types are written | The original type checker with add-ons, for example for Django; Pyright is quicker |
| **Pyright** | Larger Python code | You use VS Code | Fast and exact; stricter for old code |
| **PHPStan** | PHP projects | More than a small script | Finds mistakes without running; start at a low level |
| **RuboCop** | Ruby projects | More than one person writes | Checks and repairs; switch off rules you dislike |
| **golangci-lint** | Go projects | Always | Runs many checks at once; needs one settings file |
| **Checkstyle** | Java projects | Company rules for style | Keeps the same style in large Java teams; it does not find mistakes in the logic, SonarQube does |
| **SonarQube** | Companies with many projects | Management wants one report | All languages in one place; single tools are enough for one app |

## 6. Find Security Problems Before Launch

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Trivy** | Packages, images, settings | Every project with containers | Covers more kinds than others for free |
| **Grype / Syft** | Images and lists of parts | A customer or law asks for an SBOM | Syft makes the list, Grype checks it; Trivy does both simpler |
| **OSV-Scanner** | Packages | Quick check in each build | Quick and with few false alarms because it uses exact package versions; checks packages only, Trivy also checks images |
| **Semgrep** | Own code | You want own safety rules | Rules are easy to write, CodeQL's are hard |
| **CodeQL** | Code on GitHub | Public project, or paid GitHub | Follows data deeper than Semgrep; slower |
| **Bandit** | Python code | Every Python web app | Quick and simple; finds only known patterns |
| **Gitleaks** | Every repository | Before each commit | Fast and free; stops a key before it is out |
| **TruffleHog** | Old repositories | You fear keys in the history | Tests if a key still works, Gitleaks does not |
| **ZAP** | Test copy of your site | Before launch, no budget | Free scanner, Burp's is paid; an expert finds more |
| **Nuclei** | Own servers | Check for known holes each week | Thousands of ready checks; permission needed |
| **Burp Suite** | Work of security experts | An expert tests by hand | The best tool for an expert who tests by hand; its scanner costs money, ZAP is free |
| **Snyk** | Companies | One service with support | Good advice for repairs; Trivy is free |
| **Renovate** | All code hosts | Updates are forgotten | Works with GitLab and others and has far more settings; Dependabot is simpler but only for GitHub |
| **Dependabot** | GitHub projects | Nothing should be installed | One switch in GitHub; fewer settings |
| **Cosign** | Released images and files | Others install your software | Shows that nobody changed it; signing without own keys writes who built it into a public list, so private projects should use own keys |

## 7. Accessibility and Speed

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **axe-core** | Public websites | Every public site | Runs inside your tests; finds about half, people find the rest |
| **Lighthouse** | Public pages | Before launch | Free, already in Chrome and explains each problem; it measures your computer, real phones tell more |
| **Pa11y** | Many pages | Check a whole site at night | Simple command; axe-core is used in tests |
