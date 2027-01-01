# Factory, workshop, warehouse, stock, transport

**People:** store keeper, machine operator, supervisor, buyer, quality, dispatch, driver, accountant, owner. *Often forgotten:* the night shift, gloves, dust, noise and no internet in the hall.

**First version usually:** items, goods in, goods out, stock now, low-stock alarm, one daily report.
**Usually later:** machine connection, planning, quality, barcode for everything, customer portal, vehicle routes.

## Questions worth asking
1. What is counted today and how wrong is it usually? (A system cannot fix stock that nobody counts.)
2. Must a product be traced back to batch and supplier? Does it expire?
3. Which machines should be read, from which maker, and is there a network socket? Only read, or also control?

## Must never go wrong
| Action | Protection |
|---|---|
| Stock changed without trace | Only entries (in, out, move, correct), each with person and reason; stock = sum |
| Same slip scanned twice | Slip number is unique |
| Bad batch | From one batch find every customer in minutes: batch number on each movement |
| Machine gets a wrong command | First version only reads. Control needs the machine maker and a safety person |
| No network in the hall | Scanner or phone keeps working and sends later |

## Data
`records` items, orders · `money` stock entries and value · `sensor` machine values, averaged by minute · `image` damage and delivery photos · `pdf` delivery notes, labels, test certificates · `map` vehicles and routes.
Machines: Modbus or OPC UA through a gateway on a separate network, `lookup_kb.py --domain protocols`.

## Ready-made first
ERPNext or Odoo (complete), Zoho Inventory (small), InvenTree (parts), ThingsBoard (machines), Traccar (vehicles). Often best: keep Tally for accounts and add one small stock or scanning app that gives it a file.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: e-way bill, goods above ₹50,000 | Made before the truck leaves; number, vehicle, distance and end time saved. States may differ | [official FAQ](https://docs.ewaybillgst.gov.in/html/faq.html) |
| ○ India: e-way bill number | **14 digits from 1 Jan 2027** (before 12): save as text | [note](https://www.taxscan.in/gst/new-e-way-bill-numbering-format-from-2027-all-you-need-to-know) |
| ○ India: GST e-invoice above ₹5 crore turnover | Number and QR from the portal; from 1 Jan 2027 also own invoices for reverse charge and imported services | [note](https://taxguru.in/goods-and-service-tax/invoice-reverse-charge-invoices-import-services-1-january-2027.html) |
| ✔ India: medicines | QR or barcode with batch and expiry for the 300 listed brands; vaccines, narcotics and cancer medicines from 1 Jul 2027 | [PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/dec/doc_10759_20261215_10162901.pdf) |
| ✔ India: packed food | Batch, made-on and use-by for each batch. Good practice: the earliest expiry goes out first | [FSSAI](https://www.fssai.gov.in/docs/food-law/regulations/Comp_Labelling_Display_Version_IX_04_12_2026.pdf) |
| ○ India: products that need the BIS mark | Licence number for each product, warn when it ends | [BIS](https://www.bis.gov.in/scheme-i-mark-scheme/) |
| ○ India: trackers in buses and some trucks (AIS-140) | Approved device that reports to the government; your app is extra | state transport office |
| ✔ EU: batteries of electric vehicles, scooters and industry above 2 kWh (passport from 18 Feb 2027; QR on all batteries); wood, coffee, cocoa, rubber, palm, soya, cattle (from 30 Dec 2026, small firms 30 Jun 2027) | Record for each battery; place of the farm and check number for each lot | [Batteries](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1542), [Forests](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R2650) |

## Common mistakes
- Everything at once. Start with one store or one line, 4 weeks, then the next.
- Starting with a wrong first count. Plan the counting day in `to_arrange`.
- Machines reachable from the internet.
- Units: box, piece, kg. Save one base unit and the conversion.
