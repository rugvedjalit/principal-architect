# KB: More Login, Security, Payments, Monitoring and Product Tools

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain security -q <word>` — no web search needed.*

The first choices are in [security-auth-payments-obs-ai.md](./security-auth-payments-obs-ai.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Login
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Auth.js (NextAuth)** | Login library (JavaScript) | Existing Next.js apps | Open Source | **ISC (Permissive)** (now kept by the Better Auth team, who suggest Better Auth for new work) |
| **Passport** | Login building block (Node) | Existing Express apps | Open Source | **MIT** (**QUIET: no change since 2024**; you build the screens and safety yourself) |
| **Logto** | Login server with ready pages | Apps with several customers | Open Source + Paid Cloud | **MPL-2.0** (only changed files must stay open) |
| **ZITADEL** | Login server | Companies with many customer organisations | Open Source + Paid Cloud | **⚠️ AGPL-3.0** since version 3 |
| **Casdoor** | Login server | Many login ways with an admin screen | Open Source + Paid Cloud | **Apache-2.0** (read its security notes and keep it updated) |
| **Authelia** | Login wall for own servers | Protecting tools on your server | Open Source | **Apache-2.0** (not a customer login system) |
| **Dex** | Login bridge (OpenID Connect) | Kubernetes and internal tools | Open Source | **Apache-2.0** (no user screens) |
| **Firebase Authentication** | Login service | Phone apps, login by SMS | Free Tier + Paid | Proprietary (SMS codes cost money; hard to leave) |
| **Amazon Cognito** | Login service | AWS apps | Free Tier + Paid | Proprietary (stiff pages and settings; hard to move users out) |
| **Microsoft Entra ID** | Company login | Staff of Microsoft companies | Free Tier + Paid | Proprietary (for customers there is another product (External ID)) |
| **Okta** | Company login | Large companies | Paid | Proprietary (high price) |
| **Stytch / Descope** | Login service | Login without passwords | Free Tier + Paid | Proprietary (price per user) |
| **Spring Security** | Login and rights (Java) | Spring Boot apps | Open Source | **Apache-2.0** (much to learn: use the defaults) |
| **Casbin** | Rights library (many languages) | Roles and rules inside the app | Open Source | **Apache-2.0** (simple roles need no library) |
| **Open Policy Agent** | Rules engine | Same rules over many services | Open Source | **Apache-2.0** (own rule language) |
| **Cerbos** | Rights service | Rights that change often | Open Source + Paid Cloud | **Apache-2.0** (one more service) |
| **SimpleWebAuthn** | Passkeys (TypeScript) | Login by fingerprint or face | Open Source | **MIT** (offer a second way in) |

## 2. Keys, Attacks and Safe Servers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **HashiCorp Vault** | Key store | Existing users | Source-Available + Paid | **⚠️ BUSL 1.1** (OpenBao is the open follower) |
| **Azure Key Vault** | Key store | Azure apps | Paid | Proprietary (Azure only) |
| **Vaultwarden / Bitwarden** | Password store for people | Passwords of the team | Open Source + Paid | **⚠️ AGPL-3.0** (back it up well) |
| **Cloudflare Turnstile** | "Are you human" check | Forms without puzzles | Free Tier + Paid | Proprietary (check it on the server too) |
| **ALTCHA** | "Are you human" check on your server | Privacy-friendly forms | Open Source + Paid | **MIT** (stops simple robots only) |
| **CrowdSec** | Blocks known attackers | Own public servers | Open Source + Paid | **MIT** (shares attacker addresses with its community) |
| **Fail2ban** | Blocks after wrong logins | Every own Linux server | Open Source | **⚠️ GPL-2.0** (fine for use; also switch off password login) |
| **Coraza** | Web attack filter | With Caddy or Envoy | Open Source | **Apache-2.0** (needs tuning against false alarms) |
| **AWS WAF** | Web attack filter | AWS systems | Paid | Proprietary (price per rule and request) |
| **Wazuh** | Watches servers for attacks | Companies that need security records | Open Source + Paid | **⚠️ GPL-2.0** (needs a strong server and a person) |
| **Falco** | Watches containers for attacks | Kubernetes systems | Open Source | **Apache-2.0** (needs tuning) |
| **Suricata** | Watches network traffic | Own networks | Open Source | **⚠️ GPL-2.0** (needs a network expert) |
| **pfSense / OPNsense** | Firewall | Own office or server room | Open Source + Paid | **BSD-2** for OPNsense (one wrong rule can lock you out) |
| **Let's Encrypt** | Free https certificates | Every public site | Free | Free service (renew by machine: lifetimes are getting shorter) |

## 3. Payments
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PayPal / Braintree** | Payment company | Buyers in many countries who already have PayPal | Paid | Proprietary (read the rules for frozen money) |
| **Adyen** | Payment company | Large shops in many countries | Paid | Proprietary (for larger sales) |
| **Square** | Payment company | Shops with a counter | Paid | Proprietary (few countries) |
| **Mollie** | Payment company | Shops in Europe | Paid | Proprietary (Europe only) |
| **Checkout.com** | Payment company | Larger online companies | Paid | Proprietary (for larger sales) |
| **Cashfree / PayU / CCAvenue** | Payment companies | Shops in India: UPI, cards, payouts | Paid | Proprietary (compare price, payout time and support) |
| **PhonePe / Paytm** | Payment companies | UPI in India | Paid | Proprietary (read the business rules first) |
| **Paystack / Flutterwave** | Payment companies | Shops in Africa | Paid | Proprietary (check your country) |
| **Mercado Pago** | Payment company | Latin America | Paid | Proprietary (check your country) |
| **Xendit / Midtrans** | Payment companies | South-East Asia | Paid | Proprietary (check your country) |
| **Klarna** | Buy now, pay later | Shops in Europe and the USA | Paid | Proprietary (extra rules for credit) |
| **Polar** | Seller of record | Software sellers: it handles sales tax | Paid | Proprietary (young company) |
| **Chargebee / Recurly** | Subscriptions | Companies with many plans | Paid | Proprietary (Stripe Billing may be enough) |
| **Hyperswitch** | Payment switch | Several payment companies behind one API | Open Source + Paid Cloud | **Apache-2.0** (handling cards yourself needs PCI checks) |
| **Kill Bill** | Subscription system | Own billing in Java | Open Source | **Apache-2.0** (large system) |
| **RevenueCat** | Subscriptions in phone apps | App Store and Play Store purchases | Free Tier + Paid | Proprietary (price grows with sales) |

## 4. Watch the System
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Jaeger** | Follows requests through services | Several services | Open Source | **Apache-2.0** (use it with OpenTelemetry) |
| **Elastic Stack (ELK)** | Logs and search | Existing users | Open Source + Paid | **⚠️ AGPL-3.0, SSPL or ELv2** (needs much memory) |
| **Graylog** | Log server | Company logs with rights | Open Source + Paid | **⚠️ SSPL** |
| **Splunk** | Logs and security | Banks and large companies | Paid | Proprietary (very expensive with much data) |
| **OpenObserve** | Logs, numbers and traces in one program | Small teams with an own server | Open Source + Paid | **⚠️ AGPL-3.0** (younger than Grafana) |
| **ClickStack (HyperDX)** | Logs, traces and screen recordings | Teams with ClickHouse | Open Source + Paid Cloud | **MIT** (belongs to ClickHouse; young) |
| **Coroot** | Finds causes without changing the app | Own servers and Kubernetes | Open Source + Paid | **Apache-2.0** (needs a recent Linux kernel) |
| **Fluent Bit** | Collects and sends logs | Every larger system | Open Source | **Apache-2.0** (settings take time) |
| **Vector** | Collects and sends logs | Fast, one program | Open Source | **MPL-2.0** (belongs to Datadog) |
| **Grafana Alloy** | Collects logs, numbers and traces | Grafana users; follows Promtail and Grafana Agent | Open Source | **Apache-2.0** (own settings language) |
| **Nagios** | Watches servers | Existing set-ups | Open Source + Paid | **⚠️ GPL-2.0** (old style: Zabbix or Prometheus for new work) |
| **Checkmk** | Watches servers and networks | Many machines and network devices | Open Source + Paid | **⚠️ GPL-2.0** (larger version is paid) |
| **Dynatrace** | Full monitoring service | Large companies | Paid | Proprietary (high price) |
| **Amazon CloudWatch / Azure Monitor** | Monitoring of the cloud | Apps on that cloud | Paid | Proprietary (log price surprises: set how long logs stay) |
| **PagerDuty** | Wakes the right person | Teams on duty day and night | Free Tier + Paid | Proprietary (price per person) |
| **Opsgenie** | Wakes the right person | None: move away | Paid | Proprietary (**ENDING: Atlassian switches it off on 2027-04-05 and deletes the data**; use PagerDuty, Jira Service Management or Better Stack) |
| **Healthchecks.io** | Alarm when a job did not run | Backups and nightly jobs | Open Source + Paid Cloud | **BSD-3** (small and very useful) |
| **Gatus** | Checks addresses from a file | Status page kept in git | Open Source | **Apache-2.0** (no screen for settings) |
| **Firebase Crashlytics** | Crash reports of phone apps | Android and iPhone apps | Free | Proprietary, free (Google service) |

## 5. Learn How People Use It
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **PostHog** | Product numbers, recordings, flags and tests | One tool for a product team | Open Source + Paid Cloud | **MIT** with paid parts (hide private data in recordings) |
| **Matomo** | Visitor numbers on your server | Government and privacy rules | Open Source + Paid | **⚠️ GPL-3.0** (some add-ons are paid) |
| **Plausible** | Simple visitor numbers | Small sites without cookie banner | Open Source + Paid Cloud | **⚠️ AGPL-3.0** |
| **Umami** | Simple visitor numbers | Own server, very light | Open Source + Paid Cloud | **MIT** (basic reports) |
| **Google Analytics** | Visitor numbers | Google Ads users | Free Tier + Paid | Proprietary (needs consent in many countries) |
| **Mixpanel / Amplitude** | Product numbers | Product teams without own server | Free Tier + Paid | Proprietary (price grows with events) |
| **Microsoft Clarity** | Screen recordings and heat maps | See where visitors get stuck | Free | Proprietary, free (needs consent in many countries) |
| **Unleash** | Switches for features | Turn a feature on for some users | Open Source + Paid | **⚠️ AGPL-3.0** since version 7 |
| **Flagsmith** | Switches for features | Simple flags, own server possible | Open Source + Paid Cloud | **BSD-3** core |
| **GrowthBook** | Tests of two versions | Teams with a data warehouse | Open Source + Paid Cloud | **MIT** with paid parts |
| **LaunchDarkly** | Switches for features | Large companies | Paid | Proprietary (a table in your database is enough for a few switches) |
| **OpenFeature** | Common way to ask for flags | Change the flag product later | Open Source | **Apache-2.0** (a standard, not a product) |

## 6. Content Systems
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Payload** | Content system and backend (TypeScript) | Next.js sites with own data types | Open Source | **MIT** (needs developers) |
| **Sanity** | Content service | Teams that edit together | Free Tier + Paid | Proprietary (content lives in its cloud) |
| **Contentful / Storyblok** | Content service | Large marketing teams | Free Tier + Paid | Proprietary (large price steps) |
| **Drupal** | Content system (PHP) | Government and large sites with many rights | Open Source | **⚠️ GPL-2.0** (big updates need planning) |
| **Joomla** | Content system (PHP) | Existing sites | Open Source | **⚠️ GPL-2.0** (fewer users each year) |
| **TYPO3** | Content system (PHP) | Companies and government in Germany | Open Source | **⚠️ GPL-2.0** (few specialists elsewhere) |
| **Wagtail** | Content system (Python, Django) | Django teams | Open Source | **BSD-3** (needs developers) |
| **Keystone** | Content system (Node) | Existing GraphQL projects | Open Source | **MIT** (slow development: Payload for new work) |
| **Decap CMS / Sveltia** | Editing pages kept in git | Small static sites | Open Source | **MIT** (editors need an account) |
| **Umbraco** | Content system (.NET) | .NET agencies | Open Source + Paid | **MIT** (add-ons and cloud are paid) |
| **BookStack / Wiki.js / Outline** | Own wiki | Staff handbook | Open Source | **MIT / AGPL-3.0 ⚠️ / BSL ⚠️** (check the one you choose) |

## 7. Connect Products Without Much Code
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **n8n** | Automation with a screen | Linking products and AI steps | Source-Available + Paid | **⚠️ Sustainable Use License** (own company use is free; not for selling it as part of your product) |
| **Zapier / Make** | Automation service | Small links without a server | Free Tier + Paid | Proprietary (price grows with steps) |
| **Activepieces** | Automation with a screen | Open follower for simple links | Open Source + Paid Cloud | **MIT** core with paid parts |
| **Huginn** | Automation (Ruby) | Hobby use | Open Source | **MIT** (few changes) |
| **Windmill** | Scripts become tools and flows | Internal tools by developers | Open Source + Paid | **⚠️ AGPL-3.0** |
| **Microsoft Power Automate** | Automation | Microsoft 365 companies | Paid | Proprietary (price per user or flow) |
| **UiPath / Robocorp** | Robots that use old screens | Old programs without an API | Paid | Proprietary (breaks when the screen changes: an API is always better) |
| **ToolJet** | Staff screens with little code | Internal tools | Open Source + Paid | **⚠️ AGPL-3.0** |
| **Budibase** | Staff screens with little code | Internal tools and forms | Open Source + Paid | **⚠️ GPL-3.0** (limits in the free version) |
| **Retool** | Staff screens with little code | Companies that pay for speed | Free Tier + Paid | Proprietary (price per user) |
| **Airtable / Notion** | Tables and notes as a service | First lists before you build | Free Tier + Paid | Proprietary (not a backend for a real product) |
| **Formbricks / Typeform / Google Forms** | Forms and surveys | Questions without building | Open Source + Paid | **⚠️ AGPL-3.0** for Formbricks, the others are services |
