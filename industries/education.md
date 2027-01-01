# Education: schools, colleges, coaching, online courses

**People:** student, parent, teacher, class teacher, office, fees desk, head, transport. *Often forgotten:* one parent with three children, separated parents, a teacher who leaves in the middle of the year.

**First version usually:** students and classes, attendance, fees with receipts, notices. For courses: lessons, tests, progress.
**Usually later:** timetable maker, bus tracking, report cards for every board, parent app.

## Questions worth asking
1. Is this for the office, for teaching, or both? (They are two different products.)
2. Are students below 18, and who gives permission for their data?
3. Which reports must go to the board or government, and in which format?

## Must never go wrong
| Action | Protection |
|---|---|
| Marks changed after publishing | Locked after publishing; a change needs a second person and a reason |
| Fee paid but not recorded | Receipt number from the database; daily comparison with bank and payment provider |
| A parent sees another child | Every query checks the parent-child link; tested with two families |
| Test ends when the internet drops | Answers saved on the phone every few seconds and sent again |
| New school year | Students move to a new class, history stays in the old year |

## Data
`records` students, attendance, marks · `money` fees · `pdf` report cards, certificates with a QR check page · `video` lessons (watch the delivery cost) · `document` homework · `image` student photos (private).

**Busiest times:** attendance at 9:00, results day (everybody in the same 10 minutes), last day for fees. Plan for these, not for the average. Make result pages ready in advance.

## Ready-made first
Moodle or Frappe LMS (teaching), OpenEduCat, Gibbon or Frappe Education (office). Custom only for what they cannot do.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: DPDP exception for schools is narrow | Following a pupil is allowed only for teaching and safety, a bus only during the ride. Photos, marketing and sharing still need a parent's consent. Not clear whether learning apps count as a school: assume they do not | [Rules, Fourth Schedule](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| ✔ India: APAAR id | Optional field with the consent, or "refused"; never block an admission because of it | [APAAR](https://apaar.education.gov.in/about) |
| ○ India: UDISE+ | Fields and export that match the government form | [UDISE+](https://udiseplus.gov.in) |
| ✔ India: coaching centres (model guidelines 2024 and state laws) | Show tutors, courses, fees and refund policy. Many states have their own law: ask which. Age limit 16 and refund in 10 days come from news reports (○) | [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2298513&reg=48&lang=2) |
| ✔ India: adverts of coaching centres | No false ranks or results. Keep the student's written yes for name and photo (○) | same PIB page |
| ✔ US: FERPA | Parent sees the record within 45 days; written consent before sharing; list of who received it; rights move to the student at 18 | [eCFR](https://www.ecfr.gov/current/title-34/subtitle-A/part-99) |

## Common mistakes
- Trackers and adverts on pages used by children.
- Roll number as password, or result pages that open by changing a number in the address.
- Teachers must type everything twice. Attendance for 40 students should take under one minute.
