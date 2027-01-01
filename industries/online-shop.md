# Online shop, marketplace, delivery orders

**People:** buyer, guest buyer, packer, delivery person, support, accountant, owner; in a marketplace also sellers. *Often forgotten:* the person who handles returns.

**First version usually:** products, cart, address, payment or cash on delivery, order status, stock, invoice, returns.
**Usually later:** coupons, wallet, reviews, recommendations, own app, many warehouses.

## Questions worth asking
1. How many products and orders a day now? Who types in products and takes the photos?
2. Sell your own goods only, or other sellers too? (Other sellers means payouts, tax and disputes: a much larger system.)
3. Who delivers, where, and how are returns and refunds done today?

## Must never go wrong
| Action | Protection |
|---|---|
| Last piece sold twice | Lower the stock with a condition in the database (`stock >= quantity`); hold it for some minutes during payment |
| Paid twice, or paid without an order | Order first, then payment; the provider's signed message decides, not the browser; same message twice does nothing |
| Price changed on the way | The server calculates every price, discount and tax again |
| Refund | Separate entry linked to the payment; limit and second approval |
| Festival sale | Load test at 10 times normal; product pages from cache; a waiting page |

## Data
`records` products, orders · `money` payments, refunds, stock entries · `image` product photos in 3 sizes through a CDN · `search` PostgreSQL first, its own search server later (a copy, may be some seconds old) · `pdf` invoices, kept as issued · `map` delivery zones or PIN codes · `session` cart.

## Ready-made first
Shopify (nobody technical, quick start), WooCommerce (small, own website), Medusa or Saleor (own rules, developers). Build from nothing only when the way of selling is truly unusual.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: E-Commerce Rules, changed in 2026: prices (start date 1 Jan 2027 ○) | A discount shows the **lowest price of the last 30 days** before it: keep the price history of every product | [Gazette](https://consumeraffairs.gov.in/public/upload/admin/cmsfiles/whatsnews/E_Commerce_Amendment_Rules_2026_2026-09-11_18-12-39.pdf) |
| ✔ India: same rules, product page | Seller name, address, phone, e-mail, GST number, country of origin, importer, best-before, returns and who pays for them | same |
| ✔ India: same rules, complaints | Named complaints officer; ticket copy to the buyer; answer in 48 hours, solve in 1 month | same |
| ✔ India: same rules, honest design | No false hurry, no item added by itself, no hidden fee. Yearly self-check, certificate shown on the site. Marketplace: mark paid listings, explain the ranking | same |
| ○ India: packed goods (Legal Metrology) | Maker, net quantity, MRP, origin and care contact also in the online listing. Filter by country of origin for imported goods from 1 Jul 2027 | [note](https://www.scconline.com/blog/post/2026/02/21/legal-metrology-packaged-commodities-amendment-rules-2026-explained/) |
| ✔ India: GST rates and invoice | Mainly 5%, 18% and 40% since 22 Sep 2025: a table with "valid from", never in code. HSN code 4 or 6 digits by turnover | [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163555), [HSN](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf) |
| ○ India: GST e-invoice, for sales to businesses above ₹5 crore turnover | Number and QR from the government portal; from ₹10 crore within 30 days | [note](https://tickmarks.in/e-invoicing-rules.html) |
| ✔ India: marketplace that collects money for sellers | Keep back 0.5% tax for each seller, monthly report | [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf) |
| ✔ EU: button to step back from the contract (since 19 Jun 2026); product safety | "Withdraw from contract here" with a receipt; maker and EU contact in each listing | [Withdrawal](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023L2673), [Safety](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R0988) |
| ○ UK: full price from the start, no false reviews; subscriptions from 1 Jan 2027 | All fees in the first price; reminder before renewal, easy stop online | [note](https://www.hilldickinson.com/our-view/articles/digital-markets-competition-and-consumers-act-2024-new-consumer-law-protections-now-in-force/) |

## Common mistakes
- Card numbers on your own server. Use the payment provider's page.
- Cash on delivery without checking the phone number: many returns.
- Delivery fee shown only at the last step: people leave, and in some countries it is not allowed.
- No plan for the days when payment works but the delivery company's system is down.
