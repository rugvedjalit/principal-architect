# Rules for Every Project (Load With the Industry File)

**Rules checked: 2027-01-01.** ✔ = read on the official page. ○ = from another source: open
the official page before you rely on it. Older than 180 days: check everything again.
Guidance only, not legal advice. Put the ones that apply in `rules` in `project.json`.

## India
| Rule | What the software must do | From | Source |
|---|---|---|---|
| ✔ Personal data (DPDP Act 2023, Rules 2025): notice and consent | Plain notice of what and why, separate from other text; "withdraw" as easy as "agree"; show a privacy contact; correct and delete on request | Main duties **13 May 2027**: design for it now | [Rules](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| ✔ DPDP: children below 18 | Checked consent of a parent; no tracking or targeted adverts. Narrow exceptions for schools and health care | 13 May 2027 | same |
| ✔ DPDP: security | Encryption or masking, access rights, access log, backup; keep the data and logs of processing at least 1 year, then delete unless another law needs them ("delete my account" must not remove these early); duty written into supplier contracts | 13 May 2027 | same |
| ✔ DPDP: data leak | Tell every affected person and the Board without delay; full report in 72 hours. Needs a list of who is affected and a ready message | 13 May 2027 | same |
| ✔ CERT-In directions 2022 | Report listed incidents in **6 hours**; logs for 180 days (keep a copy in India); correct clock (NTP); a named contact | now | [Directions](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf) |
| ○ Company account books in software | History of every change that cannot be switched off; backup of the books on a server in India | now | [ICAI journal](https://cajournal.icai.org/article-details/audit-trail-requirements-responsibilities) |
| ○ Aadhaar | Checking it offline needs registration with UIDAI for some methods. Good practice: accept another paper, never show the number, cover the first 8 digits, keep no copies | now | [UIDAI](https://uidai.gov.in/en/ovse) |
| ○ Photos, sound or video made by AI, and sites where users upload | Ask the uploader, show a label, keep the mark in the file; remove on an official order within 3 hours | 20 Feb 2026 | [summary](https://www.scconline.com/blog/post/2026/02/12/it-rules-2026-ai-and-intermediary-compliance/) |
| ○ Signing online | Aadhaar eSign or a signature certificate. Not for wills and powers of attorney | now | [law firm](https://www.amsshardul.com/insight/modernizing-e-signature-laws-in-india/) |

## Other countries
| Rule | What the software must do | From | Source |
|---|---|---|---|
| ✔ EU (UK similar): GDPR | Legal ground for each purpose; access, copy, delete; leak report in 72 hours; consent before trackers; parent consent below 16 (some countries 13) | now | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) |
| ✔ EU: AI Act, high-risk uses (education, hiring, credit, some insurance, public services) | Human check, logs, risk file, notice | delayed to **2 Dec 2027** | [EU page](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) |
| ✔ EU: AI Act, telling people | Say that they talk to an AI; mark pictures, sound and video made by it | 2 Aug 2026 | [AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689) |
| ✔ EU: Accessibility Act (shops, banks, e-books, transport) | Keyboard, screen reader, contrast, captions (EN 301 549, near WCAG 2.1 AA) | 28 Jun 2025 | [Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0882) |
| ✔ US: children under 13 (COPPA) | Checked parent consent, written security and deletion plan | since 22 Apr 2026 | [Federal Register](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule) |
| ✔ Cards, worldwide: PCI DSS 4.0.1 | Use the payment provider's page or fields, so card numbers never reach you | now | [PCI SSC](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1) |

Another country: ask the user, then find its data protection authority's own site.
