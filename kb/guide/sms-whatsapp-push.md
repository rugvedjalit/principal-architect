# Where, when and why: sms-whatsapp-push

One row for each tool in [`../sms-whatsapp-push.md`](../sms-whatsapp-push.md), which has the use, the price and the licence.

## 1. SMS & OTP

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **MSG91** | SMS codes in India | Your users are in India | Helps with DLT rules; cheaper there than Twilio |
| **Exotel** | Phone and SMS in India | Calls, missed calls and SMS together | Strong in phone functions such as call menus and missed calls, where MSG91 is mainly for messages; India first |
| **Gupshup** | WhatsApp campaigns in India | Marketing sends many messages | Ready campaign tools; direct WhatsApp API is cheaper |
| **Plivo** | SMS in many countries | Price matters | Often cheaper than Twilio for the same message; fewer extra products and guides |
| **Twilio** | SMS and calls worldwide | Users in many countries | Widest reach and best guides; not the cheapest |
| **Vonage** | SMS and calls worldwide | Second provider, or better price in your country | Does the same job as Twilio, so it is good as a second way when one fails; compare the price for your country |
| **Amazon SNS / AWS End User Messaging** | Apps on AWS | You want one bill | No new company; less help with Indian rules than MSG91 |

## 2. WhatsApp

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **WhatsApp Business Cloud API** | Messages in India, Brazil and others | Users read WhatsApp more than SMS | Read more often and can answer; templates must be approved |

## 3. Push Notifications *(No Cost per Message)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Firebase Cloud Messaging** | Phone and web notifications | You have an app | Free for all platforms; OneSignal adds a screen for marketing |
| **Apple Push Notification service** | iPhone notifications | Always behind iPhone notifications | The only way on iPhone; Firebase uses it for you |
| **Web Push (VAPID)** | Installable web apps | No store app | Free and built into browsers, no extra service to pay (messages pass through Google, Apple or Mozilla); on iPhone it works only after the user adds the app to the home screen |
| **OneSignal** | Notifications by marketing | People without code send messages | Screen and groups ready; Firebase is free but bare |
| **ntfy** | Alarms to staff | A server or job must call a person | One line in any script sends an alarm to a phone; for messages to customers use Firebase or OneSignal |

## 4. Without Any Provider

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Printed token slip or QR** | Camps, counters, clinics | Phones or net may fail | Works for everybody, no cost per message |
| **Display screen and voice call-out** | Waiting rooms | All wait in one place | No phone number needed; SMS only for people outside |
