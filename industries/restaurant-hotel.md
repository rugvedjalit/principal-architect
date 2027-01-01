# Restaurants, cafes, cloud kitchens, hotels, homestays

**People:** guest, waiter, kitchen, cashier, reception, housekeeping, manager, owner with several branches. *Often forgotten:* the kitchen, which has wet hands, noise and no time to read.

**First version, restaurant:** menu, table or counter order, kitchen slip, bill, day closing.
**First version, hotel:** rooms and dates, booking, check-in and check-out, bill, room cleaning status.
**Usually later:** food-delivery apps, loyalty points, recipes and stock, booking-site connection.

## Questions worth asking
1. Restaurant: must billing continue when the internet is down? (Almost always yes.) Which printers are there?
2. Hotel: from where do bookings come today: phone, walk-in, Booking.com, others?
3. How many branches, and who may give discounts or cancel a bill?

## Must never go wrong
| Action | Protection |
|---|---|
| Room sold twice | The database refuses overlapping dates for one room; booking sites go through a channel manager |
| Order lost between table and kitchen | Kitchen confirms; alarm after some minutes; paper printer as second way |
| Bill deleted to take cash | Bills are cancelled, never deleted, with reason, name and time; daily report to the owner |
| Internet down at the counter | Local copy works, numbers per counter, sent later |
| Price change during the evening | The price is copied into the order line |

## Data
`records` menu, orders, bookings, guests · `money` bills, advances · `image` dishes, rooms; identity papers (private, delete early) · `pdf` bills.

## Ready-made first
Petpooja or similar (restaurant billing), TastyIgniter or URY (open source), QloApps (small hotel). A restaurant rarely needs custom billing; a QR menu or a booking page beside it is the usual small build.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: FSSAI number | The 14-digit number on every bill and receipt | [FSSAI order](https://www.fssai.gov.in/upload/advisories/2021/10/6156936ac80bbOrder_License_Number_Print_01_10_2021.pdf) |
| ✔ India: menu of larger businesses (central licence or 10+ places) | Calories for each serving, allergens, and the 2,000 kcal sentence | [FSSAI](https://www.fssai.gov.in/docs/food-law/regulations/Comp_Labelling_Display_Version_IX_04_12_2026.pdf) |
| ○ India: service charge | Never added by itself, under any name. A tip is the guest's choice | [news, Nov 2026](https://www.barandbench.com/news/restaurants-and-hotels-cannot-levy-mandatory-service-charge-delhi-high-court-clarifies) |
| ✔ India: GST on rooms up to ₹7,500 a night | 5% since 22 Sep 2025. Rate by price of the night, in a table with "valid from" | [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163555) |
| ○ India: GST on restaurants | Usually 5%; 18% in hotels with expensive rooms. One tax setting for each place | [note](https://www.taxmann.com/post/blog/cbic-issued-faqs-to-explain-criteria-procedures-and-gst-implications-for-restaurant-services-supplied-at-specified-premises/) |
| ✔ India: foreign and OCI guests, also homestays (Rules 2025) | Electronic guest register, kept at least 1 year. **Form III** (before Form C) to the government portal within 24 hours of arrival and again of departure | [Rules, court copy](https://www.thc.nic.in/Central%20Governmental%20Rules/Immigration%20and%20Foreigners%20Rules,%202025..pdf) |
| ○ India: Aadhaar at check-in | Checking Aadhaar by QR may need registration with UIDAI. Good practice: accept other papers, keep no copies and no full number (a ban on copies is announced, not confirmed) | [UIDAI](https://uidai.gov.in/en/ovse) |
| ✔ EU: short-term rental | Registration number in the listing, where the country asks for it (since 20 May 2026) | [Regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1028) |

## Common mistakes
- Small buttons and long forms at the counter. An order should take under 30 seconds.
- Promising a live connection to food or booking apps before they have accepted you as a partner.
- Photos of identity cards in a WhatsApp group or open folder.
