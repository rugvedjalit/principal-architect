# KB: More Queues, Workflows, Live and Email Tools

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain comms -q <word>` — no web search needed.*

The first choices are in [queues-streaming-comms.md](./queues-streaming-comms.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Background Jobs by Language
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Sidekiq** | Jobs on Redis (Ruby) | Rails apps | Open Source + Paid | **⚠️ LGPL-3.0** (larger features are paid) |
| **Solid Queue** | Jobs in the database (Ruby) | New Rails apps, no Redis | Open Source | **MIT** (for normal load) |
| **Laravel Horizon** | Watches Laravel jobs on Redis (PHP) | Laravel apps | Open Source | **MIT** (needs Redis or Valkey) |
| **Hangfire** | Jobs in the database (.NET) | .NET apps with a screen for jobs | Open Source + Paid | **⚠️ LGPL-3.0** (Redis storage is paid) |
| **Quartz** | Timed jobs (Java, .NET) | Java business apps | Open Source | **Apache-2.0** (for timing; use a queue for much work) |
| **Spring Batch** | Large nightly jobs (Java) | Files and bookings at night | Open Source | **Apache-2.0** (too much for small jobs) |
| **Asynq** | Jobs on Redis (Go) | Go apps with Redis | Open Source | **MIT** (still below version 1) |
| **Oban** | Jobs in PostgreSQL (Elixir) | Phoenix apps | Open Source + Paid | **Apache-2.0** (larger features are paid) |
| **RQ** | Jobs on Redis (Python) | Simple Python jobs | Open Source | **BSD-2** (fewer features than Celery) |
| **Huey** | Jobs on Redis or SQLite (Python) | Small Python apps | Open Source | **MIT** (one maintainer) |
| **MassTransit** | Messages (.NET) | .NET services | Open Source + Paid | **Apache-2.0** up to version 8, version 9 is paid (fixes for version 8 were promised only until the end of 2026: check before you choose it) |
| **Wolverine** | Messages and jobs (.NET) | .NET apps with PostgreSQL | Open Source + Paid | **MIT** (small team) |

## 2. Message Brokers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Apache ActiveMQ / Artemis** | Message broker (Java) | Java companies with JMS | Open Source | **Apache-2.0** (RabbitMQ is easier for others) |
| **Apache RocketMQ** | Message broker | Very much traffic, common in Asia | Open Source | **Apache-2.0** (much of the help is in Chinese) |
| **ZeroMQ** | Message library | Inside own programs | Open Source | **MPL-2.0** (no broker: nothing is kept) |
| **NSQ** | Message broker (Go) | Existing systems | Open Source | **MIT** (slow development: NATS for new work) |
| **Beanstalkd** | Small job queue | Existing systems | Open Source | **MIT** (few changes) |
| **IBM MQ / Solace** | Message broker | Banks | Paid | Proprietary (expensive) |
| **Azure Event Hubs / Event Grid** | Event services | Azure apps | Paid | Proprietary (Azure only) |
| **Amazon SNS / EventBridge** | Event services | AWS apps | Paid | Proprietary (AWS only) |
| **WarpStream / AutoMQ** | Kafka on file storage | Much traffic at lower price | Open Source + Paid | **Apache-2.0** for AutoMQ, WarpStream is paid (slower answers than Kafka) |

## 3. Long Processes
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Camunda** | Business processes as drawings | Approvals over days in large companies | Source-Available + Paid | **⚠️ Own licence** (version 8 needs a paid licence for live use) |
| **Flowable** | Business processes as drawings (Java) | Open choice for process drawings | Open Source + Paid | **Apache-2.0** (needs Java people) |
| **Conductor** | Steps over many services | Large systems | Open Source + Paid Cloud | **Apache-2.0** (heavy for one app) |
| **DBOS** | Safe steps in PostgreSQL (TypeScript, Python, Go, Java) | Long jobs without a new server | Open Source + Paid Cloud | **MIT** (young) |
| **Hatchet** | Jobs and steps on PostgreSQL | Python, TypeScript and Go teams | Open Source + Paid Cloud | **MIT** (younger than Temporal) |
| **Dapr** | Helper beside each service | Many services in several languages | Open Source | **Apache-2.0** (one more part beside every service) |

## 4. Live Screens, Calls and Working Together
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **SignalR** | Live messages (.NET) | .NET apps | Open Source | **MIT** (best with .NET) |
| **Laravel Reverb** | Live messages (PHP) | Laravel apps | Open Source | **MIT** (Laravel only) |
| **Yjs** | Shared editing library | Several people edit one document | Open Source | **MIT** (you need a server to store it) |
| **Automerge** | Shared editing library | Offline-first documents | Open Source | **MIT** (younger than Yjs) |
| **Liveblocks** | Shared editing service | Fast start for comments and cursors | Free Tier + Paid | Proprietary (price per user) |
| **Hocuspocus** | Server for Yjs | Shared editing with Tiptap | Open Source | **MIT** (scaling needs Redis) |
| **Jitsi Meet** | Video calls | Own video meetings | Open Source | **Apache-2.0** (needs a good line and server) |
| **mediasoup** | Video server library (Node, Rust) | Own video products | Open Source | **ISC (Permissive)** (for experts: LiveKit is easier) |
| **Janus** | Video server | Special WebRTC needs | Open Source + Paid | **⚠️ GPL-3.0 or paid** |
| **coturn** | Helps calls through firewalls | Every own video or call system | Open Source | **BSD-3** (protect it, others may misuse it) |
| **Agora / Daily / Zoom Video SDK** | Video services | Calls inside your app quickly | Free Tier + Paid | Proprietary (price per minute) |
| **Asterisk / FreeSWITCH** | Phone system | Call centre, voice menu | Open Source + Paid | **⚠️ GPL-2.0 / MPL-1.1** (protect it well: phone fraud is common) |
| **Matrix (Synapse)** | Open chat network | Private company chat | Open Source + Paid | **⚠️ AGPL-3.0** |
| **Mattermost / Rocket.Chat** | Team chat on your server | Staff chat | Open Source + Paid | **⚠️ Mixed licences** (free versions have limits: read them) |
| **Stream / Sendbird** | Chat service | Chat inside your app quickly | Free Tier + Paid | Proprietary (price jumps with users) |
| **HiveMQ** | MQTT broker | Factories and cars | Open Source + Paid | **Apache-2.0** (the free version runs on one server) |
| **VerneMQ** | MQTT broker | Existing systems | Open Source | **Apache-2.0** (small team) |
| **AWS IoT Core** | MQTT service | Devices on AWS | Paid | Proprietary (price per message) |

## 5. Email and Messages to People
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Nodemailer** | Sends email (Node) | Any Node app, with a mail service behind it | Open Source | **MIT-0 (Permissive)** (does not make mail arrive: set SPF, DKIM and DMARC) |
| **React Email** | Email design (React) | Mail that looks right everywhere | Open Source | **MIT** (test in real mail programs) |
| **MJML** | Email design language | Mail design without React | Open Source | **MIT** (build step needed) |
| **Mailpit** | Catches mail while testing | Every project that sends mail | Open Source | **MIT** (for tests only) |
| **listmonk** | Newsletters on your server | Large lists at low cost | Open Source | **⚠️ AGPL-3.0** (needs a mail service behind it) |
| **Mautic** | Marketing automation | Campaigns on your server | Open Source | **⚠️ GPL-3.0** (heavy) |
| **Mailchimp** | Newsletter service | Small marketing teams | Free Tier + Paid | Proprietary (price grows with the list) |
| **Zoho Mail / Google Workspace / Microsoft 365** | Mail boxes for staff | info@your-company | Paid | Proprietary (not for automatic mail from the app) |
| **Novu** | One place for mail, SMS and push | Many kinds of messages | Open Source + Paid Cloud | **MIT** core with paid parts |
| **Knock / Courier** | Message service | Many kinds of messages without own server | Free Tier + Paid | Proprietary (price per message) |
| **Infobip / Sinch** | SMS and chat company | Large senders in many countries | Paid | Proprietary (contract) |
| **Telegram Bot API** | Chat bot | Free messages to people who use Telegram | Free | Proprietary, free (the user must write first) |
| **Slack / Microsoft Teams webhooks** | Messages to staff | Alarms to the team | Free Tier + Paid | Part of the product (not for customers) |
