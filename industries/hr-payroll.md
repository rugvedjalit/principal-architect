# HR, attendance, leave, payroll, hiring

**People:** employee, manager, HR, payroll person, accountant, contract worker, applicant. *Often forgotten:* people without e-mail or smartphone, and people who have left but need papers.

**First version usually:** employee list, attendance, leave with approval, documents, monthly file for payroll.
**Usually later:** own salary calculation, performance, hiring, expense claims.

## Questions worth asking
1. Should it **calculate** salary, or only give attendance to the accountant or a payroll service? (The second is ten times smaller and safer.)
2. Shifts, overtime, several places, contract workers? Which attendance machine is there?
3. Who may see salaries?

## Must never go wrong
| Action | Protection |
|---|---|
| Wrong salary paid | Two runs: trial, compare with last month, second person approves, then locked |
| Rule changed by law | Rates and limits in a table with "valid from", never in code |
| Old payslip changes | Saved as issued, with all numbers used |
| A manager sees salaries of others | Rights by field, tested for each role |
| Person leaves | Login closed the same hour; papers stay as long as the law asks |

## Data
`records` employees, leave · `events` in and out times (raw, never edited; corrections beside) · `money` salary runs · `pdf` payslips, letters · `image` and face or finger data: avoid. If the machine does it, keep the pattern in the machine and take only id and time.

## Ready-made first
greytHR, Zoho Payroll, RazorpayX Payroll (India: rates kept up to date for you), Frappe HR (open source). Own payroll code only for unusual rules, with an accountant who checks every month.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: four Labour Codes replaced 29 laws (21 Nov 2025; central rules 8 May 2026) | Do not use the old Wages, PF, ESI or Gratuity Act as the source. State rules differ and are still arriving: forms, hours and limits are settings for each state | [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2357709&reg=48&lang=2) |
| ✔ India: meaning of "wages" | If the **excluded** parts (such as house rent allowance, overtime, bonus; not basic pay and dearness allowance) are more than 50% of the total, the extra is added back to wages before PF, ESI and gratuity | [Labour Ministry FAQ](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf) |
| ✔ India: payslip and registers (central form) | Payslip by pay day with all parts and deductions; registers may be electronic, kept 5 years | [Form V](https://www.labour.gov.in/static/uploads/2026/05/6eb0c35ba63b776487a025e5123b6b12.pdf) |
| ✔ India: pay dates | Monthly pay by the 7th; full settlement within 2 working days after leaving; overtime at double rate; letter for every worker | same FAQ |
| ✔ India: EPF and ESI limits | EPF limit ₹25,000 since 17 Sep 2026 (before ₹15,000); ESI ₹21,000. Save with "valid from" | [EPF](https://www.labour.gov.in/static/uploads/2026/09/2b0f1dbbd3769fc388416186ec145328.pdf), [ESI](https://www.labour.gov.in/static/uploads/2026/12/c04cb2d8b2c5c0cf867ffa37f23f7f43.pdf) |
| ✔ India: income tax on salary (Income-tax Act 2025 from 1 Apr 2026) | New form numbers: 16 is now 130, 24Q is 138, 12BB is 124. Keep the old ones for 2025-26 | [Income-tax site](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-06/Navigator%201.pdf) |
| ○ India: professional tax | Table for each state; at most ₹2,500 a year | state tax office |
| ✔ India: fingerprint and face | Consent is not needed for work purposes (DPDP Act, section 7), but security and leak duties apply. Good practice, not law: offer another way | DPDP Act on meity.gov.in |
| ○ EU: pay transparency; AI in hiring is high-risk | Pay range in job adverts, no question about old salary; a person decides, not the AI | [Directive](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32023L0970) |

## Common mistakes
- Following employees by GPS all day. Only the moment of check-in, and tell them.
- Tax rates remembered by the AI agent. Always the official page and an accountant.
- The first real month run without a month of parallel running beside the old way.
