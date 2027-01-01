# Where, when and why: queues-streaming-comms

One row for each tool in [`../queues-streaming-comms.md`](../queues-streaming-comms.md), which has the use, the price and the licence.

## 1. Background Job Queues & Message Brokers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **pg-boss / River / Graphile Worker** | Background work in the main database | Mails, PDFs and reminders at normal load | No new server, and a job is saved together with your data; Redis queues are faster |
| **BullMQ** | Node apps with Valkey | Many jobs a second, delays, limits | More functions than pg-boss; needs Valkey |
| **Celery / Dramatiq / Sidekiq** | Python (first two), Ruby (Sidekiq) | Work longer than a web request | The normal choice in their language; Dramatiq is simpler than Celery |
| **RabbitMQ** | Between several programs | Messages need different ways and rules | Smart delivery in any language; normal queues delete a message after reading, so for long history Kafka is stronger |
| **Amazon SQS** | Apps on AWS | Work must wait safely | No server and very low price; RabbitMQ has more rules |
| **Google Cloud Tasks / Azure Service Bus** | Apps on Google or Azure | Calls must be repeated later (Tasks), or programs exchange messages (Service Bus) | No server to run; Service Bus can do much more, such as several receivers and order; stay with your cloud |
| **Upstash QStash** | Vercel and Workers apps | There is no server that could run jobs | Calls your address again until it works; costs per message |

## 2. Event Streaming & Pub/Sub Platforms

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **NATS JetStream** | Between services, also at the edge | Many small quick messages | Small and easy next to Kafka; fewer connected tools |
| **Apache Kafka** | Large companies, many readers | Very many events that must be read again later | Keeps history and has the most connectors; heavy for one app |
| **Redpanda** | Same places as Kafka | You need Kafka with less care | One program without Java; licence is not open source |
| **Apache Pulsar** | Very large platforms | Queue and history for many customers in one | Separates storage and work; harder than Kafka |
| **AWS Kinesis / Google Pub/Sub** | Apps on that cloud | Events come in large, changing amounts | No servers; harder to leave than Kafka |

## 3. Durable Workflows & Saga Orchestration

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Temporal** | Orders, payments, steps over days | A process must survive crashes and waiting | Goes on exactly where it stopped; for simple jobs a queue is enough |
| **Restate** | Same kinds of work as Temporal | You want one small program | Lighter to run than Temporal; younger and not open source |
| **Trigger.dev / Inngest** | TypeScript apps on Vercel and others | Long jobs without own workers | Little code and a good screen; Temporal is stronger |
| **AWS Step Functions** | Lambda systems | Steps over several AWS services | Draws the flow, no server; price per step |

## 4. Real-Time (WebSockets / WebRTC / IoT MQTT)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Native SSE (HTTP)** | Status, news, AI answers on the page | Only the server sends | Plain HTTP, no new library; WebSockets when both sides talk much |
| **Centrifugo** | Live updates for any language | Many thousands of open connections | Takes the load away from your app; Socket.IO sits inside Node |
| **Socket.IO / Soketi** | Chat and games in Node apps | Both sides send often | Connects again by itself, plain WebSockets do not |
| **Ably / Pusher** | Live functions without own server | Small team, users worldwide | Nothing to run; price grows with open connections |
| **LiveKit** | Calls, classes, voice assistants | You build video into your app | Open and complete; Jitsi is ready as a whole program |
| **EMQX / Eclipse Mosquitto** | Sensors and devices | Devices speak MQTT | Mosquitto is small and free, EMQX is for very many devices |

## 5. Transactional Email Relays *(Never Self-Host Raw VPS SMTP!)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Amazon SES** | Mail from your app | Many mails at low cost | Cheapest; Postmark or Resend are easier to start |
| **Postmark** | Codes, receipts | Mail must arrive within seconds | Very good arrival; no mass advertising |
| **Resend** | Mail from TypeScript apps | You want to send today | Simplest to use; younger than Postmark |
| **SendGrid / Mailgun / Brevo** | Receipts and newsletters | Both kinds from one company | One account for both; keep addresses for both kinds apart |
| **Postal** | Own mail server | Law forbids outside services | Full control; mails often land in spam, so avoid it otherwise |
