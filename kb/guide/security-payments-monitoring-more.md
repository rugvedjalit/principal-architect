# Where, when and why: security-payments-monitoring-more

One row for each tool in [`../security-payments-monitoring-more.md`](../security-payments-monitoring-more.md), which has the use, the price and the licence.

## 1. Login

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Auth.js (NextAuth)** | Existing Next.js apps | Already there, or no database for sessions | Many logins by Google and others; Better Auth has more for new work |
| **Passport** | Existing Express apps | Only when it already runs | Very many login ways; you build the rest |
| **Logto** | Products with several customers | Login pages for many apps | Nicer and lighter than Keycloak; younger |
| **ZITADEL** | Software sold to companies | Each customer manages its own users | Customers and rights built in; licence AGPL |
| **Casdoor** | Own login with many providers | Asian logins such as WeChat | Very many providers; check safety news |
| **Authelia** | Own servers | Tools without login must be protected | Tiny, with second step; not for customers |
| **Dex** | Kubernetes, internal tools | Link to an existing company login | Only a bridge, so small; no own users |
| **Firebase Authentication** | Phone apps | Login by phone number | Quick on phones; users live at Google |
| **Amazon Cognito** | Apps on AWS | AWS only, large number of users | Cheap with many users and fits AWS rights; its pages and settings are clumsy, Better Auth is nicer to build with |
| **Microsoft Entra ID** | Staff login | The company has Microsoft 365 | Staff use their normal login; not for shop customers |
| **Okta** | Large companies | Many programs, strict rules | Has the most ready links to company programs; expensive, Keycloak is free but is your work |
| **Stytch / Descope** | Apps without passwords | Login by link, code or passkey | These ways are finished; Better Auth does it in your database |
| **Spring Security** | Java apps | Always with Spring Boot | Covers nearly every kind of login and is well tested; complex, so keep its defaults |
| **Casbin** | Inside the app | Roles plus special rules | Rules in a file, many languages; a role table is simpler |
| **Open Policy Agent** | Many services | The same rule everywhere | One place for rules that many services share; has its own language, Cerbos is easier to read |
| **Cerbos** | Beside the app | Rights change often and need tests | Easier to read than OPA; one more service |
| **SimpleWebAuthn** | TypeScript login | You add passkeys | Does the hard part; Better Auth has it as an add-on |

## 2. Keys, Attacks and Safe Servers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **HashiCorp Vault** | Large companies | Only when your company already uses it | Gives each program short-lived keys; OpenBao does the same with an open licence |
| **Azure Key Vault** | Azure apps | You are on Azure | Keeps keys safe without a server and logs each use; only useful on Azure |
| **Vaultwarden / Bitwarden** | Team passwords | Passwords are shared in chats today | Own server and all devices; not for keys of apps |
| **Cloudflare Turnstile** | Public forms | Robots fill your forms | No picture puzzles as in reCAPTCHA; outside service |
| **ALTCHA** | Public forms | No outside service allowed | Stays on your server; weaker against clever robots |
| **CrowdSec** | Public servers | Many attacks on several servers | Learns from others' attacks, Fail2ban only from your logs |
| **Fail2ban** | Each public Linux server | Always with open SSH | Small and simple; CrowdSec sees more |
| **Coraza** | In Caddy or Envoy | Own server needs a web filter | Checks requests with the free OWASP rules on your own server; Cloudflare does this with no care at all |
| **AWS WAF** | Before apps on AWS | Attacks on an AWS app | Close to ALB and CloudFront; price per rule |
| **Wazuh** | Companies with many machines | Rules demand watching and records | Free full package; needs a person each day |
| **Falco** | Kubernetes, containers | Somebody must see break-ins | Watches what programs really do; needs tuning |
| **Suricata** | Own network | You control the network line | Sees attacks on the wire; for network people |
| **pfSense / OPNsense** | Office or server room | Router with real rules and VPN | Replaces expensive devices; learn it first |
| **Let's Encrypt** | Every public site | Always | Free and by machine; Caddy does it for you |

## 3. Payments

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PayPal / Braintree** | Shops with buyers abroad | Buyers trust PayPal | Many have an account; offer it beside cards |
| **Adyen** | Large shops in many countries | Shop and counter in one system | One contract worldwide; not for small shops |
| **Square** | Shops with a counter | USA, UK, Japan and a few more | Till and online together; few countries |
| **Mollie** | Small shops in Europe | iDEAL, Bancontact and others | Easy contract and the local ways Europeans like to pay; only for companies in Europe, Stripe works wider |
| **Checkout.com** | Large online companies | High volume and special prices | More control than Stripe; needs volume |
| **Cashfree / PayU / CCAvenue** | Shops in India | Compare with Razorpay, or payouts | Cashfree is strong in payouts; ask for the real fee |
| **PhonePe / Paytm** | Shops in India | Mostly UPI | Customers in India know and trust the names, and both also take cards and net banking; compare fees and guides with Razorpay |
| **Paystack / Flutterwave** | Shops in Africa | Nigeria, Ghana, Kenya and others | Local cards and mobile money, Stripe has few |
| **Mercado Pago** | Latin America | Brazil, Argentina, Mexico | Local ways such as Pix; not elsewhere |
| **Xendit / Midtrans** | South-East Asia | Indonesia, Philippines | Offer the local wallets and banks that Stripe lacks there; of no use in other regions |
| **Klarna** | Fashion, furniture | Customers want to pay later | Can raise sales; fee and credit rules |
| **Polar** | Software sellers | Small developer product | Takes care of sales tax; young next to Paddle |
| **Chargebee / Recurly** | Companies with subscriptions | Many plans, changes and reminders | More rules than Stripe Billing; extra cost |
| **Hyperswitch** | Large payment volume | Two or more payment companies | Sends each payment the best way; only at volume |
| **Kill Bill** | Own billing | Special rules and Java people | Free and can follow any billing rule; much work to run, Stripe Billing is ready at once |
| **RevenueCat** | Phone apps with subscriptions | App Store and Play Store | Both stores in one; do not build it yourself |

## 4. Watch the System

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Jaeger** | Several services | A request is slow and nobody knows where | Free and simple for traces; SigNoz shows logs too |
| **Elastic Stack (ELK)** | Companies with much logging | Only when it already runs | The strongest search in logs; needs much memory, Loki or OpenObserve need far less |
| **Graylog** | Company logs | Rights and alarms on logs | Easier than ELK for logs; licence SSPL |
| **Splunk** | Banks, security teams | Money is there, rules are strict | Very strong search over every kind of log, liked by security teams; very expensive, Graylog or OpenObserve cost less |
| **OpenObserve** | Small teams | Much logging, small server | One program and cheap storage; younger |
| **ClickStack (HyperDX)** | Teams with ClickHouse | Logs with recordings of users | Connects logs with recordings of what the user did, on fast ClickHouse; younger than SigNoz |
| **Coroot** | Own servers, Kubernetes | Nobody has time to add measuring code | Sees services without code change; new Linux needed |
| **Fluent Bit** | On each server | Logs must go to one place | Uses very little memory, so it can run everywhere; Vector can change and split logs better |
| **Vector** | On each server | Logs must be changed or split | Fast with clear rules; larger than Fluent Bit |
| **Grafana Alloy** | On each server | You use Grafana | One collector for numbers, logs and traces instead of three; without Grafana the OpenTelemetry collector is more neutral |
| **Nagios** | Existing set-ups | Only when it already runs | Thousands of checks; Zabbix is easier |
| **Checkmk** | Many machines and switches | Network and servers together | Finds devices by itself; best parts are paid |
| **Dynatrace** | Large companies | Very many services | Finds services and the cause of trouble by itself; high price, SigNoz is free but leaves the thinking to you |
| **Amazon CloudWatch / Azure Monitor** | Apps on that cloud | Always as a base there | Already on; weak for reading over services |
| **PagerDuty** | Teams on duty | Somebody must wake at night | Calls the next person if nobody answers; price per person |
| **Opsgenie** | Only teams that still have it | Move before 5 April 2027, then the data is deleted | Not better any more: it is switched off; use PagerDuty or Better Stack |
| **Healthchecks.io** | Backups, nightly jobs | Every job that may fail silently | Made for jobs that did not run, and its service watches from outside; Uptime Kuma can do it too on your own server |
| **Gatus** | Small systems | Checks should be in git | All checks are in one file that can be reviewed in git; Uptime Kuma is easier because you click |
| **Firebase Crashlytics** | Phone apps | Every store app | Free and good for phones; Sentry also covers the server |

## 5. Learn How People Use It

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PostHog** | Web products | You want to know what users do | Numbers, recordings and flags in one; heavy to host yourself |
| **Matomo** | Government, health, Europe | Data must stay at home | Most like Google Analytics on your server |
| **Plausible** | Small sites | Only visitors and sources matter | One simple page without cookies; few details |
| **Umami** | Small sites, own server | Free and light | Easiest to host; fewer reports than Matomo |
| **Google Analytics** | Sites with Google Ads | You pay for adverts | The closest link to Google Ads in both directions; needs consent, Plausible or Matomo are kinder to privacy |
| **Mixpanel / Amplitude** | Apps and products | Product team asks where users stop | Show exactly at which step users give up, better than Google Analytics; the price grows with use, PostHog can be hosted yourself |
| **Microsoft Clarity** | Public sites | You want to watch visitors struggle | Free recordings and heat maps, others ask money for them; users must agree first |
| **Unleash** | Larger teams | Turn functions on for some users | Own server and strong rules; a table is enough for few |
| **Flagsmith** | Web and phone apps | Flags with own server | Easier to host yourself than most, with an open licence; Unleash has stronger rules |
| **GrowthBook** | Products with many users | Which version sells more? | Right statistics on your own data; needs traffic |
| **LaunchDarkly** | Large companies | Hundreds of flags | The most finished product for hundreds of flags and teams; expensive, Unleash or Flagsmith are open |
| **OpenFeature** | In your code | The flag product may change | A common way to ask for flags, so you can change the product later without rewriting; it is no flag product itself |

## 6. Content Systems

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Payload** | Next.js sites | Content with special data | Lives inside your app, Strapi runs apart; needs developers |
| **Sanity** | Media and marketing | Several people edit at once | Very flexible editor; content in its cloud |
| **Contentful / Storyblok** | Large marketing teams | Many sites and languages | Proven (Contentful), visual editing (Storyblok); large price steps |
| **Drupal** | Government, universities | Many roles and content kinds | Stronger rights than WordPress; harder |
| **Joomla** | Existing sites | Only when it already runs | Between WordPress and Drupal; fewer helpers each year |
| **TYPO3** | Companies in Germany | German agencies care for it | Strong for many sites; few people elsewhere |
| **Wagtail** | Django sites | You have Django | Pleasant editor in Python; WordPress needs no developer |
| **Keystone** | Existing projects | Only when it already runs | GraphQL from a data model; Payload is more active |
| **Decap CMS / Sveltia** | Static sites | One or two editors | No server at all; not for many editors |
| **Umbraco** | .NET sites | Agency works with .NET | Friendly editor in .NET; fewer themes |
| **BookStack / Wiki.js / Outline** | Staff knowledge | Answers are lost in chats | BookStack is easiest, Outline looks best, Wiki.js is flexible |

## 7. Connect Products Without Much Code

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **n8n** | Office automation | Programs must pass data to each other | Own server, no price per step as with Zapier; licence limits resale |
| **Zapier / Make** | Small offices | Nobody technical | Most ready links; price grows with use |
| **Activepieces** | Office automation | You want an open licence | Simple and MIT; fewer links than n8n |
| **Huginn** | Private projects | You like to tinker | Can watch websites and act freely on your server; little activity, n8n is easier and more alive |
| **Windmill** | Developer teams | Scripts need a button, a plan and rights | Real code with a screen; n8n is easier for others |
| **Microsoft Power Automate** | Microsoft 365 companies | Mails, Teams and Excel | Already in many contracts; clumsy outside Microsoft |
| **UiPath / Robocorp** | Offices with old programs | No API exists | Works like a hand on the screen; breaks when screens change |
| **ToolJet** | Internal tools | Forms over databases | Like Appsmith with a nice editor; licence AGPL |
| **Budibase** | Internal tools | Forms and own small tables | Brings its own database; limits in the free version |
| **Retool** | Internal tools in companies | Speed is worth a price per user | The quickest and most polished way to build staff tools; price per user, Appsmith is free |
| **Airtable / Notion** | First lists and notes | Before you build | Working today without developer; move on when it grows |
| **Formbricks / Typeform / Google Forms** | Questions to customers | Only answers are needed | Google is free, Typeform looks best, Formbricks is your own |
