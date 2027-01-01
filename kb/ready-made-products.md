# KB: Ready-Made Products: Use, Extend or Build?

*Look here before planning a custom system. If a product covers about 80% of the need, setting it up is usually cheaper than building. Ask for a trial with the client's own data before deciding.*
*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). Use locally via `scripts/lookup_kb.py --domain readymade`.*

## 1. Business: ERP, Stock, Accounts, CRM
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **ERPNext (Frappe)** | Full business system | Accounts, GST, stock, factory, HR in one place | Open Source + Paid | **⚠️ GPLv3**. Strong in India; needs someone to set it up |
| **Odoo** | Full business system | Sales, stock, factory, website, accounts | Open Source + Paid | **⚠️ LGPLv3** (Community) / paid Enterprise. Accounting and some apps are only in Enterprise |
| **TallyPrime / Zoho Books / Zoho Inventory** | Accounts and stock (India) | GST accounts the client's accountant already knows | Paid | Proprietary. Often best to connect to it, not replace it |
| **InvenTree** | Parts and stock | Workshops, electronics, spare parts | Open Source | **MIT** |
| **Twenty / SuiteCRM / HubSpot** | Customer list and sales (CRM) | Leads, calls, deals | Open Source + Paid | **⚠️ AGPLv3** (Twenty, SuiteCRM) / proprietary with a free plan (HubSpot) |

## 2. Online Shop
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Shopify** | Hosted shop | Start selling in days, apps for everything | Paid | Proprietary (monthly fee plus payment fees). Best when nobody technical is there |
| **WooCommerce** | Shop on WordPress | Small shop with a website, full control | Open Source | **⚠️ GPLv3 or later** (update plugins every week) |
| **Medusa / Saleor** | Shop engine with API | Own design or special rules, developers available | Open Source + Paid | **MIT** (Medusa, except its Enterprise parts) / **BSD-3** (Saleor) |

## 3. School and Training
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Moodle** | Online courses | Lessons, homework, tests, marks | Open Source + Paid | **⚠️ GPLv3** (powerful, needs care to look simple) |
| **Frappe LMS / Open edX** | Online courses | Simple modern academy (Frappe); very large courses (Open edX) | Open Source + Paid | **⚠️ AGPLv3** (both) |
| **OpenEduCat / Gibbon / Frappe Education** | School office | Admission, fees, attendance, timetable | Open Source + Paid | **⚠️ LGPL** (OpenEduCat, on Odoo) / **⚠️ GPLv3** (Gibbon, Frappe Education) |

## 4. Health
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenMRS / Bahmni** | Patient records for clinics and hospitals | Low-cost hospital system, used in many countries | Open Source | **⚠️ MPL-2.0 with health disclaimer** (OpenMRS) / **⚠️ AGPLv3** (Bahmni) |
| **OpenEMR / Frappe Health** | Clinic records and billing | Small clinic, appointments, prescriptions | Open Source | **⚠️ GPLv3** (both) |

## 5. Hotel, Restaurant and Bookings
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Cal.com / Cal.diy** | Appointments | Book a time with a person, calendar sync | Proprietary + Open Source | **MIT** (Cal.diy), but its makers advise it only for personal use, not production; Cal.com itself is a paid service |
| **QloApps** | Hotel booking and front desk | Small hotels: rooms, website booking | Open Source | **⚠️ OSL-3.0** |
| **TastyIgniter / URY** | Restaurant orders | Online orders and tables (TastyIgniter); restaurant on ERPNext (URY) | Open Source | **MIT** (TastyIgniter) / **⚠️ AGPLv3** (URY) |
| **Petpooja** | Restaurant billing (India) | Counter billing, kitchen slips, food-app orders | Paid | Proprietary |

## 6. People and Payroll
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Frappe HR** | HR and payroll | Attendance, leave, payslips with Indian tax | Open Source + Paid | **⚠️ GPLv3**. Check the newest tax and labour rules before the first payroll |
| **greytHR / Zoho Payroll / RazorpayX Payroll** | Payroll service (India) | EPF, ESI, TDS files kept up to date for you | Paid | Proprietary. Tax rules change every year: usually wiser than own payroll code |

## 7. Websites, NGO and Public Service
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **WordPress / Ghost** | Website and blog | Company site, news, pages the client edits | Open Source + Paid | **⚠️ GPLv2** (WordPress) / **MIT** (Ghost) |
| **Astro / Hugo** | Fast site without a database | Company site that rarely changes, almost free to host | Open Source | **MIT** (Astro) / **Apache-2.0** (Hugo) |
| **CiviCRM** | Members and donations | NGO: donors, receipts, events | Open Source | **⚠️ AGPLv3** |
| **DIGIT (eGov) / Decidim** | City services | Complaints, licences, property tax (DIGIT); public votes and ideas (Decidim) | Open Source | **MIT** (DIGIT) / **⚠️ AGPLv3** (Decidim). DIGIT is large: for a city, not a village office |
| **osTicket / Zammad / Chatwoot** | Help desk and complaints | Tickets, e-mail, WhatsApp and chat in one place | Open Source + Paid | **⚠️ GPLv2** (osTicket) / **⚠️ AGPLv3** (Zammad) / **MIT** (Chatwoot core) |

## 8. Factory and Buildings
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **openMAINT / Atlas CMMS** | Repairs and maintenance | Machines, buildings, planned service | Open Source | **⚠️ AGPLv3** (openMAINT) / **⚠️ AGPLv3** (Atlas CMMS) |
| **OpenProject / Plane** | Project plans | Tasks, timeline, construction progress | Open Source + Paid | **⚠️ GPLv3** (OpenProject) / **⚠️ AGPLv3** (Plane) |
