# Company websites, portfolios, blogs, landing pages

**People:** visitor, the person who edits, the person who answers enquiries. *Often forgotten:* who will write the words and take the photos. This delays more sites than the code.

**First version usually:** home, what we do, about, contact, privacy page. 4 to 6 pages.
**Usually later:** blog, more languages, customer login, chat.

**Keep it small:** this is Tier 1, mostly without server or database. In stages 4 to 9 write one line for what does not apply, and do only backup, basic security and release.

## Questions worth asking
1. What should a visitor **do**: call, write on WhatsApp, buy, book, apply? One main action.
2. Who changes the texts later, and how often? (Never: simple static site. Monthly: WordPress or a small CMS.)
3. What exists: domain, old site, logo, colours, photos, Google Business Profile?

## Words, look and being found
- Write the texts before the design. First screen: what you do, for whom, where, and the button.
- Real photos of people and work instead of stock pictures. Ask permission.
- One title and description for each page, real headings, pictures with `alt`, sitemap, company details as structured data (`LocalBusiness`), same address and phone as in the Google Business Profile.
- An old site: list all old addresses and forward each one to the new page, or the place in Google is lost.
- Nobody can promise "first in Google". Promise a fast, clear, correct site.

## Must never go wrong
| Action | Protection |
|---|---|
| Enquiry lost | Saved **and** sent; a test enquiry every week; spam protection |
| Site hacked | Few plugins, automatic updates, second factor, backup outside the host |
| Domain lost | In the client's name and e-mail, renewed automatically |
| Slow on a phone | Main picture visible in 2.5 seconds on mobile internet; pictures in 3 sizes |

## Data
`text` pages in files or CMS · `image` · `records` enquiries (delete after about a year).

## Ready-made first
Astro or Hugo (rarely changes, almost free hosting), WordPress or Ghost (client edits), a site builder when nobody technical will ever help.

## Rules to check
*First read [../references/common-rules.md](../references/common-rules.md) (personal data, leaks, children, cards). Checked 2027-01-01. ✔ = read on the official page, ○ = other source: open the official page first.*

| Rule | What the software must do | Source |
|---|---|---|
| ✔ India: company with a website (Incorporation Rules, rule 26) | Home page shows name, registered office, CIN, phone, e-mail and a contact for complaints | [Rule, copy](https://ca2013.com/rule/2-26-incorporation-rules/) |
| ✔ EU: cookies | Nothing except necessary cookies before the visitor agrees. No trackers means no banner | [ePrivacy](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02002L0058-20091219) |
| ✔ Accessibility, everywhere | Aim at WCAG 2.2 AA: keyboard, contrast, `alt`, labels, zoom | [W3C](https://www.w3.org/WAI/standards-guidelines/wcag/) |
| ○ India: accessibility (RPwD Act, IS 17802) | Also for private firms; stricter rules are in draft | [summary](https://trilegal.com/digital-accessibility-india/) |
| ○ India: .in domain | The owner must finish an identity check or the domain is stopped: put it in `to_arrange` | [registrar](https://support.enom.com/support/solutions/articles/201000126061--in-domain-policies) |
| ○ US: private sites (ADA) | No fixed technical rule, but many court cases: follow WCAG AA | ask a lawyer |

## Common mistakes
- Moving pictures and sliders instead of a clear sentence.
- Cookie banner copied from elsewhere while no cookies are used, or trackers that start before the yes.
- Contact form without a privacy note.
- Fonts, pictures or texts taken from other sites without permission.
