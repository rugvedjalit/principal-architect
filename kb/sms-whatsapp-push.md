# KB: SMS, OTP, WhatsApp & Push Messages

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain messaging` — no web search needed.*

**Plan lead time first.** In India every business SMS needs registration on a telecom DLT platform: the organisation, the sender name (header) and each message template. In the USA, application-to-person SMS needs 10DLC or toll-free registration. Start weeks before launch, and confirm current rules with the provider.

## 1. SMS & OTP
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **MSG91** | SMS, OTP, WhatsApp (India) | Indian OTP and alerts with DLT support | Paid | Proprietary SaaS (**DLT registration first**; message text must match the approved template exactly) |
| **Exotel** | Calls and SMS (India) | Phone calls, missed-call and SMS flows | Paid | Proprietary SaaS (**DLT registration first**) |
| **Gupshup** | WhatsApp and SMS (India, global) | Conversations and campaigns in India | Paid | Proprietary SaaS (provider fee on top of Meta's fee) |
| **Plivo** | SMS and voice (global) | Lower-cost international SMS | Paid | Proprietary SaaS (India needs DLT) |
| **Twilio** | SMS, WhatsApp, voice (global) | Widest country list and documentation | Paid | Proprietary SaaS (price differs strongly by country; set a spend limit; India needs DLT) |
| **Vonage** | SMS and voice (global) | Alternative to Twilio | Paid | Proprietary SaaS |
| **Amazon SNS / AWS End User Messaging** | SMS (global) | Apps already on AWS | Paid | Proprietary AWS (new accounts start with a low spend limit; India needs DLT) |

## 2. WhatsApp
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **WhatsApp Business Cloud API** | WhatsApp directly from Meta | Confirmations, reminders, two-way chat | Paid | Proprietary (business verification; the person must opt in; messages you start need an approved template; replies within 24 hours are free-form) |

## 3. Push Notifications *(No Cost per Message)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Firebase Cloud Messaging** | App and web push | Android, iPhone and web notifications | Free | Proprietary Google (delivery is not guaranteed; never the only way to send something urgent) |
| **Apple Push Notification service** | iPhone push | Required path for iPhone notifications | Free | Proprietary Apple (needs the yearly developer membership for apps) |
| **Web Push (VAPID)** | Browser push | Installable web apps without an app store | Standard (Free) | Open standard (iPhone: only after the person adds the app to the home screen) |
| **OneSignal** | Push, email and SMS service | Marketing and product messages without code | Free Tier + Paid | Proprietary SaaS |
| **ntfy** | Simple push server | Alerts to your own staff's phones | Open Source + Paid Cloud | **Apache-2.0 / GPLv2** (self-host for private alerts) |

## 4. Without Any Provider
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Printed token slip or QR** | Paper | Places where phones, network or registration cannot be relied on | Printer cost only | Not software (always offer this beside SMS) |
| **Display screen and voice call-out** | TV in the hall | Queues where everyone is in the same place | Screen cost only | Not software (show token numbers, never names with health details) |
