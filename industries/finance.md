# Finance: lending, payments, wallets, insurance, accounts, societies

**People:** customer, field agent, checker, approver, accountant, auditor, complaints officer. *Often forgotten:* the auditor, who needs everything two years later.

**First question, before anything else:** *which licence or licensed partner do you have?* Lending, holding customer money, moving payments, selling insurance and giving investment advice are allowed only with one. Without it, build only internal tools.

**First version usually:** customers, applications with documents, approval by two people, entries and balances, statements, reminders.
**Usually later:** automatic decisions, collection app, connection to credit offices, investments.

## Questions worth asking
1. Who holds the money at each moment, and in which bank account?
2. Which limits need a second person?
3. What must be reported, to whom, in which format and how often?

## Must never go wrong
| Action | Protection |
|---|---|
| Balance wrong | Double-entry: every movement has two sides, entries are never changed, sums checked every night |
| Same transfer twice | One id for each instruction, kept for years; a timeout means "ask the bank", not "send again" |
| One dishonest employee | The one who enters cannot approve; both names saved |
| Interest disputed | Formula, rate and rounding saved with each calculation; worked examples agreed in writing |
| Account taken over | Second factor, alert on new phone, delay and limits after changes |

## Data
`money` entries · `records` customers, loans · `document` and `image` identity papers (encrypted, cover the numbers, log every look) · `events` audit trail that nobody can change · `pdf` statements as sent.
Night files and bank messages: `lookup_kb.py --domain protocols`.

## Ready-made first
Accounts: Tally, Zoho Books, ERPNext. Payments: a licensed payment provider. Never write your own card handling, credit score or encryption.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ○ **India: RBI rules.** Its site could not be read automatically, so every RBI row here must be checked on rbi.org.in | The directions were also regrouped on 28 Nov 2025: look for the newest one for your type of lender | [RBI](https://www.rbi.org.in) |
| ○ India: digital lending | Key Fact Statement before signing; at least 1 day to step back; no automatic higher limit; no biometric data kept; data only on servers in India | [bank's copy of the 2025 text](https://www.axis.bank.in/docs/default-source/default-document-library/reserve-bank-of-india-digital-lending-directions2025.pdf?sfvrsn=864862e_1) |
| ○ India: collecting money for other merchants | Needs authorisation and a special bank account. Use a licensed payment provider | [summary](https://www.khaitanco.com/sites/default/files/2025-10/ERGO%20-%20PA%20Master%20Directions%20-%203%20Oct%202025.pdf) |
| ○ India: payment data and saved cards | Payment data stays in India; never save a card number, only the token | [RBI FAQ](https://www.rbi.org.in/scripts/FS_FAQs.aspx?Id=130) |
| ○ India: paying online, automatic payments | Two factors, one fresh for each payment (from 1 Apr 2026); message 24 hours before each automatic debit, easy stop | [summary](https://www.khaitanco.com/sites/default/files/2026-06/ERGO_E-Mandate_Digital%20Payments_5%20June%202026.pdf) |
| ○ India: KYC and video KYC | Only by or for a regulated company; renew after 2, 8 or 10 years by risk | RBI KYC Directions |
| ○ India: insurance (IRDAI cyber guidelines, April 2026) | Report incidents in 6 hours; logs 180 days | [summary](https://taxguru.in/corporate-law/irdai-information-cyber-security-guidelines-2026.html) |
| ✔ India: SEBI, accessible apps and sites of brokers, advisers and funds | Accessible design, audit and repair; deadline **31 Jan 2027** | [SEBI](https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1793363799724.pdf) |
| ○ EU: DORA | Plan for computer risks, incident reports, list of suppliers | [EIOPA](https://www.eiopa.europa.eu/digital-operational-resilience-act-dora_en) |

## Common mistakes
- Numbers with decimals (`float`) for money.
- Testing with real customer papers.
- Starting to build before the licence or partner is clear. This stops more projects than any technology.
- Tier 3 work (outside audit, security test) missing from budget and dates.
