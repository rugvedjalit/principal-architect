# Where, when and why: messaging-more

One row for each tool in [`../messaging-more.md`](../messaging-more.md), which has the use, the price and the licence.

## 1. Background Jobs by Language

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Sidekiq** | Rails apps with Redis | Many jobs | Very fast and proven; Solid Queue needs no Redis |
| **Solid Queue** | New Rails apps | Normal load | No Redis at all; Sidekiq for more speed |
| **Laravel Horizon** | Laravel with Redis | You want to see the jobs | Official screen; the database queue is enough for few jobs |
| **Hangfire** | .NET apps | Mails, reports, nightly work | Screen included and no extra server |
| **Quartz** | Java and .NET | Exact times and calendars | Strong time rules; not a work queue |
| **Spring Batch** | Banks, insurance | Millions of rows at night | Goes on after a failure; too much for small jobs |
| **Asynq** | Go apps with Redis | Many jobs | Simple like Sidekiq; River needs only PostgreSQL |
| **Oban** | Phoenix apps | Any background work | Uses PostgreSQL only; best parts are paid |
| **RQ** | Small Python apps | Few simple jobs | Learned in minutes; Celery for more |
| **Huey** | Small Python apps | Jobs without a server (SQLite) | Very light; one maintainer |
| **MassTransit** | Existing .NET services | Already there | Hides the broker; version 9 costs money |
| **Wolverine** | .NET services | Messages saved with the data | Outbox included; small team |

## 2. Message Brokers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache ActiveMQ / Artemis** | Java companies | Java programs speak JMS | Knows JMS, RabbitMQ less; old style |
| **Apache RocketMQ** | Very busy shops in Asia | Order of messages matters at volume | Proven at huge sales days; help mostly Chinese |
| **ZeroMQ** | Inside machines and programs | No broker allowed | Very fast direct links; nothing is stored |
| **NSQ** | Existing Go systems | Only when it already runs | Very easy; NATS does more |
| **Beanstalkd** | Existing systems | Only when it already runs | Tiny; pg-boss needs nothing new |
| **IBM MQ / Solace** | Banks | The bank demands it | Strong promises and support; expensive |
| **Azure Event Hubs / Event Grid** | Azure apps | Streams (Hubs), notices (Grid) | No servers; only Azure |
| **Amazon SNS / EventBridge** | AWS apps | One event, several receivers | No servers; SNS is simple, EventBridge has rules |
| **WarpStream / AutoMQ** | Large Kafka users | The Kafka bill is high | Data in cheap storage; answers a bit later |

## 3. Long Processes

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Camunda** | Insurance, banks | Business people draw the process | Everyone sees the process; version 8 costs money in live use |
| **Flowable** | Java companies | Process drawings without that price | Open core; Java people needed |
| **Conductor** | Large service systems | Steps over many services | Proven at large size; Temporal is more liked by developers |
| **DBOS** | Apps with PostgreSQL | Steps must survive a crash | Only a library, Temporal needs a server; young |
| **Hatchet** | Apps with PostgreSQL | Many AI or data jobs | Queue and steps in one; younger than Temporal |
| **Dapr** | Kubernetes, many languages | Services in three or more languages | Same functions for all; extra part beside each |

## 4. Live Screens, Calls and Working Together

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **SignalR** | .NET apps | Live screens in .NET | Chooses the best way by itself; outside .NET use others |
| **Laravel Reverb** | Laravel apps | Live screens in Laravel | Free on your server instead of Pusher |
| **Yjs** | Shared documents | Two people edit the same text | Joins changes without loss; most editors know it |
| **Automerge** | Shared data without internet | People work offline for long | Keeps the whole history; Yjs is faster in editors |
| **Liveblocks** | Shared screens | Cursors and comments this week | Nothing to host; price per user |
| **Hocuspocus** | Server for Yjs | Tiptap with shared editing | Saves documents for you; Yjs alone does not |
| **Jitsi Meet** | Own meetings | Meetings on your server | Whole program ready; LiveKit to build in |
| **mediasoup** | Own video products | Experts need full control | Very fast core; months of work |
| **Janus** | Special video systems | Links to phone systems or cameras | Many plugins; old style |
| **coturn** | Own calls | Some users cannot connect | Needed behind strict firewalls; free |
| **Agora / Daily / Zoom Video SDK** | Calls in apps | Calls should work this month | Worldwide network ready; price per minute |
| **Asterisk / FreeSWITCH** | Call centres | Phone lines and menus | No price per agent; needs phone people |
| **Matrix (Synapse)** | Government, hospitals | Private chat with others outside | Open network and encrypted; heavier than Mattermost |
| **Mattermost / Rocket.Chat** | Staff chat | Slack is not allowed | On your server; free version has limits |
| **Stream / Sendbird** | Chat in apps | Chat is not your main product | Finished chat in days; price jumps with users |
| **HiveMQ** | Factories, cars | Company support for MQTT | Very reliable; Mosquitto is free for small |
| **VerneMQ** | Existing systems | Only when it already runs | Open cluster for MQTT; small team |
| **AWS IoT Core** | Devices on AWS | Thousands of devices and certificates | No broker to run; price per message |

## 5. Email and Messages to People

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Nodemailer** | Node apps | Any mail from Node | Works with every mail service |
| **React Email** | React teams | Mails should look good | Build mails like screens; MJML without React |
| **MJML** | Any language | Mails must look right in Outlook | Solves old mail programs; extra build step |
| **Mailpit** | Developer computer | Any app that sends mail | No test mail reaches real people |
| **listmonk** | Newsletters | Ten thousand readers and more | No price per reader as Mailchimp; needs a mail service |
| **Mautic** | Marketing teams | Automatic campaigns on your server | Free next to HubSpot; heavy |
| **Mailchimp** | Small offices | Newsletter today | Very easy; expensive with a large list |
| **Zoho Mail / Google Workspace / Microsoft 365** | Staff mail | info@ and personal addresses | Zoho is cheapest, Google simplest, Microsoft with Office |
| **Novu** | Apps with many messages | Mail, SMS, push and in-app | One place and users choose the way; for one way not needed |
| **Knock / Courier** | Apps with many messages | Same without own server | Ready at once; price per message |
| **Infobip / Sinch** | Large senders | Many countries, contract | Direct links to phone companies; for small use Twilio |
| **Telegram Bot API** | Groups, staff, Telegram users | Your users have Telegram | Free, WhatsApp is not; user must write first |
| **Slack / Microsoft Teams webhooks** | Alarms to staff | The team lives in Slack or Teams | Free and two lines of code |
