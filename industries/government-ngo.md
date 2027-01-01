# Government offices, local bodies, NGOs, associations

**People:** citizen, helper at a service centre, clerk, officer, head, field worker, donor, auditor. *Often forgotten:* people who cannot read well, do not see well, share a phone, or only speak the local language.

**First version usually:** application or complaint with a number, status check, work list for the officer, letters, monthly report. For an NGO: members, donations with receipts, field visits.
**Usually later:** online payment, certificates with signature, map of complaints, public numbers.

## Questions worth asking
1. Which order, scheme or form does this follow? (Ask for the paper: it fixes the fields and the steps.)
2. Where must it be hosted, and who gives the security certificate before it goes live?
3. Which languages must the screens have (always ask, also for staff), and what is the way for people without a phone?

## Must never go wrong
| Action | Protection |
|---|---|
| Application lost | Number at once by screen, SMS or print; nothing is deleted; officer's list shows what is late |
| Decision without reason | Reason and name are needed for every refusal; the citizen can appeal |
| Officer moved to another place | Work belongs to the post, not to the person |
| Names of beneficiaries leaked | Public lists show only what the order demands |
| Donation without receipt | Number without gaps, donor details, cancelled ones stay visible |

## Data
`records` applications, people · `document` and `pdf` papers, orders, certificates · `map` wards, complaints, assets · `money` fees, donations · `events` every step of a file. Keep as long as the office's record rules say.

## Ready-made first
DIGIT (city services), osTicket or Zammad (complaints), CiviCRM (donors), ODK or KoboToolbox (field surveys), WordPress (information). Check first whether the state or centre already gives such a system free of cost.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: GIGW 3.0 for government sites and apps | **Security audit certificate before going live**, again after changes; logs 180 days | [GIGW](https://guidelines.india.gov.in/security-guidelines-and-attributes/) |
| ○ India: GIGW language and quality | Two languages with a clear switch, updated together, Unicode; a named web manager | [GIGW](https://guidelines.india.gov.in/lifecycle-management/) |
| ○ India: hosting of government work | Provider approved by MeitY, region in India, usually bought on GeM | meity.gov.in, gem.gov.in |
| ○ India: accessibility (RPwD Act, IS 17802) | WCAG 2.1 AA: keyboard, screen reader, contrast, captions; report | [Department](https://depwd.gov.in/en/notifications/) |
| ✔ India: DPDP for benefits, licences, permits | Notice, only needed data, correct data, time limit, contact link | [Rules, Second Schedule](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| ✔ India, NGO: foreign money (FCRA, Rules 2026) | Separate ledger and bank account, donor and purpose for each amount, office costs at most 20%, yearly FC-4 | [PIB](https://www.pib.gov.in/FactsheetDetails.aspx?Id=150789&reg=48&lang=2) |
| ✔ India, NGO: tax receipts for donors | Donor details; yearly **Form 113** (before 10BD) and certificate **Form 114** (before 10BE) by 31 May | [Income-tax site](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form113-114-faqs) |
| ○ US: websites of states and cities (ADA) | WCAG 2.1 AA by 26 Apr 2027 (50,000+ people) or 26 Apr 2028 | [Federal Register](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web) |

## Common mistakes
- Security audit, hosting approval and tender forgotten in the dates. They can take longer than building.
- Only English, or machine translation nobody checked.
- Asking for identity numbers that are not needed.
- A system that depends on one person who leaves. Hand over code, accounts and training to the office.
