# Real estate, land, rent, construction; and every project with maps

**People:** buyer, tenant, owner, agent, site visitor, sales manager, accountant, engineer. *Often forgotten:* two agents who claim the same customer.

**First version usually:** properties with photos and place, search by area and price, enquiry, follow-up list, visit booking.
**Usually later:** online booking money, agreements, rent collection, construction progress, plot map.

## Questions worth asking
1. Listing site, sales office tool, rent management, or land map? (Four different products.)
2. Who checks that a property is real and still free, and how often?
3. Is there a layout plan, survey file or drone picture? Which format, which coordinate system, who measured it?

## Must never go wrong
| Action | Protection |
|---|---|
| One flat or plot booked twice | One active booking for each unit, enforced by the database; a hold ends by itself |
| Wrong plot on the map | Link by plot number, not by place only; check the coordinate system with one known point; keep old versions |
| Phone numbers sold by staff | Show numbers one at a time, log it, limit exports |
| Payment plan changed | New version with the buyer's agreement; old one stays |

## Data
`records` units, leads, visits · `money` bookings, rent · `image` photos (shrink, remove hidden place data of private homes) · `map` points, plots (polygons), layers; PostGIS · `3d` and `video` tours · `pdf` agreements, brochures · `document` CAD or survey originals.

Maps: [../references/data-kinds.md](../references/data-kinds.md) section 6, `lookup_kb.py --domain maps`.

## Ready-made first
A CRM (Twenty, SuiteCRM, HubSpot, Odoo) for a sales office; WordPress for a few projects; QGIS with PostGIS for land maps.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ○ India: RERA, adverts of projects (over 500 sq m or more than 8 flats; states read the limit differently, ask the state RERA) | RERA number and authority's site on every page, picture and brochure; no publishing without it | [RERA Act, state copy](https://haryanarera.gov.in/admincontrol/acts) |
| ✔ India: RERA, money | At most 10% before the signed and registered agreement; 70% of buyers' money in a separate account for each project | [Ministry](https://www.mohua.gov.in/static/uploads/2026/01/bd301540fbe711d6c1f962008745848d.pdf) |
| ✔ India: RERA, progress | Public project page, renewed every three months | same |
| ○ Maharashtra: QR code of the project in every advert. Other states differ | Field for the QR, rules by state | [LiveLaw](https://www.livelaw.in/amp/consumer-cases/maharera-fines-promoter-for-publishing-newspaper-ad-without-clear-rera-registration-and-qr-code-518299) |
| ○ India: stamp duty and registration | Rates by state in a table; an online signature does not replace registration | state registration office |
| ✔ US: Fair Housing Act | No words or filters about race, religion, sex, family, disability, origin | [law](https://www.law.cornell.edu/uscode/text/42/3604) |
| ✔ **Maps, India:** fine map data (better than 1 m across, 3 m in height) | Only Indian-owned companies may make or own it; keep and process it in India. Street-level survey: Indian companies only | [Survey of India](https://onlinemaps.surveyofindia.gov.in/GeospatialGuidelines.aspx) |
| ○ **Maps, India:** border | The outline must match the Survey of India map, in every layer and picture; a wrong one is a crime. Google Maps: region `IN` | [Act, copy](https://www.uppolice.gov.in/Site-Content/uploaded-content/pdf/cl_amendment_act_1961.pdf) |
| ✔ **Maps, world:** OpenStreetMap | "© OpenStreetMap contributors" with link; its own tile server only for light use, nothing stored for offline | [Credit](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines), [Tiles](https://operations.osmfoundation.org/policies/tiles/) |
| ✔ **Maps, world:** Google | Keep coordinates at most 30 days; the Place ID may stay; no copying of places; **Google place results may be shown only on a Google map**, not on MapLibre or Leaflet | [Terms](https://cloud.google.com/maps-platform/terms/maps-service-terms) |

## Common mistakes
- A map on screen treated as legal proof of a border. Say on the page that it is not.
- Exact place of a home shown to everybody: show the area, the exact place after contact.
- Google Maps without a daily limit: a large bill.
- Old listings. Ask the owner every 30 days, hide when there is no answer.
