# Healthcare: clinics, hospitals, labs, camps, pharmacies

**People:** patient, family member who books for them, reception, nurse, doctor, lab, pharmacy, cashier, owner. *Often forgotten:* the patient without a phone, and two people sharing one phone number.

**First version usually:** register, book or walk in, today's list, visit note, prescription, receipt.
**Usually later:** lab machines, insurance, video calls, patient app, stock of medicines.

## Questions worth asking
1. Who may see medical details: every staff member, or only the treating doctor?
2. Do patients come by appointment, walk in, or both? What happens with emergencies?
3. Is a printed prescription enough, or must records be shared with other hospitals (ABHA)?

## Must never go wrong
| Action | Protection |
|---|---|
| Two patients mixed up | Show name, age and a second detail on every screen; warn about similar names; merging needs a senior and can be undone |
| Same time given twice | Unique rule in the database on doctor and time, for active bookings only, so a cancelled time is free again |
| A medical note changed silently | Notes are never edited; a correction is added with name and time |
| Allergy not seen | Allergy shown on top of visit and prescription |
| Internet or power fails | Paper form with the same fields, typed in later |

## Data
`records` patients and visits · `pdf` prescriptions and reports · `image` wounds, scans of old papers (private, links expire) · `medical-image` X-ray, CT (DICOM server) · `events` who opened which record.

## Ready-made first
OpenMRS or Bahmni (hospital), OpenEMR or Frappe Health (clinic). Build your own for a camp, a token queue, or a small clinic's booking.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: EHR Standards 2016 (binding through contracts and schemes) | Notes are never edited, a new version is added; who, when, what is logged; patient may see and ask for a correction; kept for the patient's life | [EHR Standards](https://www.nrces.in/download/files/pdf/nrces_ehr_stand_india.pdf) |
| ✔ India: Telemedicine guidelines 2020, only for video, audio or chat consultation | Check identity and age, save consent, doctor's registration number on the prescription, block Schedule X and narcotic medicines, keep the chat; AI must not advise or prescribe | [Guidelines](https://esanjeevani.mohfw.gov.in/assets/guidelines/Telemedicine_Practice_Guidelines.pdf) |
| ○ India: ABHA and ABDM, only to share records nationally | Keep ABHA optional; sandbox test and security audit before going live: weeks, put it in `to_arrange` | [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2281466&reg=3&lang=1), abdm.gov.in |
| ○ India: how long to keep records | At least 3 years for hospital stays, a copy within 72 hours; states may ask more. Make it a setting | ask the state health office |
| ○ India: registration of the clinic (Clinical Establishments Act or state law) | Save the registration number for each place | [Ministry](https://clinicalestablishments.mohfw.gov.in/en/about-us) |
| ○ India: medical device software (CDSCO guidance, 21 July 2026) | Booking and billing are not a device. Software that diagnoses, predicts or advises treatment may need a licence: decide before building | [CDSCO](https://www.cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/Medical-Device-Diagnostics/) |
| ✔ US: HIPAA Security Rule | Own login for each person, access log, automatic logout, encryption; contract with every supplier that sees the data. The stricter version is still only a proposal | [eCFR](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C) |
| ✔ US: new HIPAA Privacy Rule | Answer a patient's request in 15 days (until now 30); obey from **19 July 2027** | [Federal Register](https://www.federalregister.gov/documents/2026/11/19/2026-23429/hipaa-privacy-rule-changes-to-support-coordinated-care-and-individual-engagement-and-reduce) |

## Common mistakes
- Medical details in SMS, WhatsApp, file names, addresses of pages or error logs.
- A TV board that shows full names and department. Show the token number.
- AI that suggests a diagnosis or dose: this can make the software a medical device. Keep it out, or ask a specialist.
- Real patient data used for testing.
