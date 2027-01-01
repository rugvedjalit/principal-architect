# Where, when and why: security-auth-payments-obs-ai

One row for each tool in [`../security-auth-payments-obs-ai.md`](../security-auth-payments-obs-ai.md), which has the use, the price and the licence.

## 1. AuthN, AuthZ & Secrets Management

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Better Auth** | Login in TypeScript apps | Users log in to your own app | Users stay in your database and cost nothing per user; Keycloak when many apps share one login |
| **Keycloak / Authentik** | One login for many programs | Companies want their own login (SAML, OIDC) | Keycloak has all company functions for free, Authentik is lighter but some company functions cost money; both are heavier than a library |
| **Ory Kratos / SuperTokens** | Login apart from the app | Any language, own design | Kratos is only the engine, you make the pages; SuperTokens also brings ready login parts; Keycloak is a whole login server with pages |
| **Supabase Auth** | Apps on Supabase | You use Supabase | Login and table rights fit together; not alone |
| **Clerk / Auth0** | Web products of small teams | Login should be ready today | Finished pages; price per user grows, Better Auth has none |
| **WorkOS** | Software sold to large companies | A customer demands company login | Adds only this function; Keycloak is free but is your work |
| **OpenFGA / SpiceDB** | Document sharing as in Google Drive | Rights depend on folders, teams and sharing | Answers such questions fast; simple roles need only a table |
| **OpenBao / Infisical / SOPS+Age** | Keys of several apps | Keys are in files or chats today | SOPS for small teams, Infisical with a screen, OpenBao for large ones |
| **AWS / GCP Secrets Manager / Doppler** | Apps on that cloud | Keys must be changed and logged | No server; Doppler works over several clouds |

## 2. Payments, Billing & Metering *(Never Handle Raw Card PAN/CVV!)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Stripe** | Payments in most countries | Cards and subscriptions outside India | Best tools for developers; in India Razorpay fits better |
| **Paddle / Lemon Squeezy** | Software sold worldwide | You do not want to file sales tax in many countries | They are the seller and pay the tax; higher fee than Stripe |
| **Razorpay** | Payments in India | UPI, cards, net banking | All Indian ways in one; compare fees with Cashfree and PayU |
| **Lago** | Services with price per use | Bills depend on counted use | Counts and bills by any rule; Stripe Billing is enough for fixed plans |

## 3. Observability (Logs, Metrics, Traces, Errors, Uptime)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OpenTelemetry (OTel)** | In the code of every larger system | You want to measure | Change the monitoring product without changing code |
| **Grafana + Prometheus + Loki + Tempo** | Own monitoring | Several servers and somebody who cares for it | Most flexible and known; SigNoz is simpler |
| **SigNoz** | Own monitoring in one program | Logs, numbers and traces for a small team | One program instead of four; fewer ready dashboards than Grafana |
| **Uptime Kuma** | On another machine than the app | Every live system | Free alarm in minutes; Zabbix for whole networks |
| **GlitchTip** | Errors of the app | You want Sentry's function on a small server | Works with Sentry code and needs little memory; fewer functions |
| **Sentry** | Errors of web and phone apps | From the first live day | Shows the exact line and version; the best known for this |
| **Better Stack** | Uptime, logs, status page | Small team without monitoring server | All in one nice service; free tools can do it with more work |
| **Datadog / New Relic / Honeycomb** | Large systems | Many services and money for it | Everything connected and ready; very expensive with much data |

## 4. AI / LLM Serving, Routing, Tracing & Evals

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **LiteLLM** | Between app and AI models | Several AI makers, or spending limits per customer | Change the model without changing code; one more service |
| **OpenRouter** | Between app and AI models | You try many models | One account for all; your texts pass one more company |
| **Langfuse** | AI apps | You must see what the AI answered and cost | Shows each AI answer with its cost and time, free on your own server; plain logs do not show this connected |
| **Promptfoo / Arize Phoenix** | Tests of AI apps | Before each change of prompt or model | Finds worse answers before users do; Promptfoo is simplest |
| **vLLM / SGLang / Ollama** | Own AI models (Ollama: laptop) | Data may not leave the house, or very high volume | No price per text; needs graphics cards and care |
| **OpenAI / Anthropic / Google Gemini** | AI functions in apps | Quality matters and volume is normal | Strongest models, nothing to run; your data goes to them |
| **AWS Bedrock / GCP Vertex AI** | AI in companies on that cloud | Contract and data rules go through the cloud | Same bill and rights as the rest; new models may come later |
