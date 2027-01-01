# Where, when and why: messaging-more

One row for each tool in [`../messaging-more.md`](../messaging-more.md), which has the use, the price and the licence.

## 1. Background Jobs by Language

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Sidekiq** | Rails apps with Redis | Many jobs | Very fast and proven in Ruby; needs Redis, while Solid Queue uses your database |
| **Solid Queue** | New Rails apps | Normal load | Needs no Redis because jobs lie in your database; Sidekiq is faster with very many jobs |
| **Laravel Horizon** | Laravel with Redis | You want to see the jobs | Official screen; the database queue is enough for few jobs |
| **Hangfire** | .NET apps | Mails, reports, nightly work | Shows all jobs on a page and can use the database you have; Quartz is stronger with calendars |
| **Quartz** | Java and .NET | Exact times and calendars | Knows holidays and difficult time rules; it starts jobs but is no work queue, Hangfire is |
| **Spring Batch** | Banks, insurance | Millions of rows at night | Goes on after a failure; too much for small jobs |
| **Asynq** | Go apps with Redis | Many jobs | Simple, with retries and a small screen; needs Redis, River needs only PostgreSQL |
| **Oban** | Phoenix apps | Any background work | Uses PostgreSQL only; best parts are paid |
| **RQ** | Small Python apps | Few simple jobs | Learned in minutes; Celery can do more but takes longer to understand |
| **Huey** | Small Python apps | Jobs without a server (SQLite) | Runs jobs even without Redis, which Celery cannot do so simply; one maintainer |
| **MassTransit** | Existing .NET services | Only when it already runs | Hides the differences between RabbitMQ and Azure; version 9 costs money, Wolverine is free |
| **Wolverine** | .NET services | Messages saved with the data | Saves a message together with your data, so none is lost; smaller team than MassTransit |

## 2. Message Brokers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Apache ActiveMQ / Artemis** | Java companies | Java programs speak JMS | Speaks the Java standard JMS fully; for new systems RabbitMQ is easier and better known |
| **Apache RocketMQ** | Very busy shops in Asia | Order of messages matters at volume | Proven at huge sales days; help mostly Chinese |
| **ZeroMQ** | Inside machines and programs | No broker allowed | Very fast direct links; nothing is stored |
| **NSQ** | Existing Go systems | Only when it already runs | Very easy to run; NATS does the same and more, with more activity |
| **Beanstalkd** | Existing systems | Only when it already runs | Tiny and steady; pg-boss needs no extra server at all |
| **IBM MQ / Solace** | Banks | The bank demands it | Promise by contract that no message is lost, which banks ask for; expensive, RabbitMQ is free |
| **Azure Event Hubs / Event Grid** | Azure apps | Streams (Hubs), notices (Grid) | Take very many events without a server and accept Kafka programs (Hubs); only on Azure |
| **Amazon SNS / EventBridge** | AWS apps | One event, several receivers | No servers; SNS is simple, EventBridge has rules |
| **WarpStream / AutoMQ** | Large Kafka users | The Kafka bill is high | Data in cheap storage; answers a bit later |

## 3. Long Processes

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Camunda** | Insurance, banks | Business people draw the process | Everyone sees the process; version 8 costs money in live use |
| **Flowable** | Java companies | Process drawings without that price | Runs the same kind of drawn processes as Camunda without its licence price; needs Java people |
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
| **Liveblocks** | Shared screens | Cursors and comments this week | Cursors, comments and shared editing in days and nothing to host; price per user, Yjs is free but more work |
| **Hocuspocus** | Server for Yjs | Tiptap with shared editing | Saves documents for you; Yjs alone does not |
| **Jitsi Meet** | Own meetings | Meetings on your server | Whole program ready; LiveKit to build in |
| **mediasoup** | Own video products | Experts need full control | Very fast and fully in your hands; months of work, LiveKit is ready much sooner |
| **Janus** | Special video systems | Links to phone systems or cameras | Its many plugins connect phone systems and cameras, which LiveKit does less; older way of working |
| **coturn** | Own calls | Some users cannot connect | Needed behind strict firewalls; free |
| **Agora / Daily / Zoom Video SDK** | Calls in apps | Calls should work this month | Worldwide network ready; price per minute |
| **Asterisk / FreeSWITCH** | Call centres | Phone lines and menus | No price per agent; needs phone people |
| **Matrix (Synapse)** | Government, hospitals | Private chat with others outside | Open network and encrypted; heavier than Mattermost |
| **Mattermost / Rocket.Chat** | Staff chat | Slack is not allowed | On your server; free version has limits |
| **Stream / Sendbird** | Chat in apps | Chat is not your main product | Finished chat in days; price jumps with users |
| **HiveMQ** | Factories, cars | Company support for MQTT | Very reliable; Mosquitto is free for small |
| **VerneMQ** | Existing systems | Only when it already runs | Spreads over several servers with an open licence; small team, EMQX and Mosquitto have more users |
| **AWS IoT Core** | Devices on AWS | Thousands of devices and certificates | Each device has its own certificate and no broker must be run; price per message, Mosquitto is free |

## 5. Email and Messages to People

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Nodemailer** | Node apps | Any mail from Node | Works with every mail service, so you can change it later; it only sends, arrival depends on the mail service |
| **React Email** | React teams | Mails should look good | Build mails like screens; MJML without React |
| **MJML** | Any language | Mails must look right in Outlook | Solves old mail programs; extra build step |
| **Mailpit** | Developer computer | Any app that sends mail | Catches all test mails and shows them on a page, so none reaches a real person; not for live systems |
| **listmonk** | Newsletters | Ten thousand readers and more | No price per reader as Mailchimp; needs a mail service |
| **Mautic** | Marketing teams | Automatic campaigns on your server | Campaigns and contact lists without HubSpot's price; heavy to run |
| **Mailchimp** | Small offices | Newsletter today | Very easy; expensive with a large list |
| **Zoho Mail / Google Workspace / Microsoft 365** | Staff mail | info@ and personal addresses | Zoho is cheapest, Google simplest, Microsoft with Office |
| **Novu** | Apps with many messages | Mail, SMS, push and in-app | One place and users choose the way; for one way not needed |
| **Knock / Courier** | Apps with many messages | Same without own server | Ready at once with a screen for texts and user wishes; price per message, Novu can run on your server |
| **Infobip / Sinch** | Large senders | Many countries, contract | Direct links to phone companies; for small use Twilio |
| **Telegram Bot API** | Groups, staff, Telegram users | Your users have Telegram | Free, WhatsApp is not; user must write first |
| **Slack / Microsoft Teams webhooks** | Alarms to staff | The team lives in Slack or Teams | Free and two lines of code, and the team already looks there; not for alarms that must wake somebody |
