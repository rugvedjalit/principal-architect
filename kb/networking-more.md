# KB: More Gateways, Private Networks and Names

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain network -q <word>` — no web search needed.*

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. API Gateways and Web Servers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Tyk** | API gateway | Selling or sharing APIs with keys and limits | Open Source + Paid | **MPL-2.0** core (the admin screens are paid) |
| **KrakenD** | API gateway without a database | Joining several services into one answer | Open Source + Paid | **Apache-2.0** (settings live in files; some features are paid) |
| **Gravitee** | API gateway with portal | Companies with many API users | Open Source + Paid | **Apache-2.0** (heavy for one app) |
| **Amazon API Gateway** | API gateway service | Lambda functions | Paid | Proprietary (price per request) |
| **Google Apigee / Azure API Management** | API gateway service | Large companies | Paid | Proprietary (expensive) |
| **Apache HTTP Server** | Web server | Existing PHP sites, shared hosting | Open Source | **Apache-2.0** (Caddy or Nginx is simpler for new work) |
| **Microsoft IIS** | Web server | ASP.NET on Windows Server | Free | Part of Windows Server (Windows only) |
| **Nginx Proxy Manager** | Nginx with a screen | Home and small servers | Open Source | **MIT** (protect its admin page) |
| **Angie / freenginx** | Followers of Nginx | Nginx users who want another maker | Open Source | **BSD-2** (much smaller community) |

## 2. Private Networks
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **OpenVPN** | Private network | Old devices that do not know WireGuard | Open Source + Paid | **⚠️ GPL-2.0** (slower than WireGuard) |
| **NetBird** | Private network on WireGuard | Own server instead of Tailscale | Open Source + Paid Cloud | **BSD-3, server parts ⚠️ AGPL-3.0** |
| **Headscale** | Own server for Tailscale apps | Small teams that want no outside service | Open Source | **BSD-3** (not made by Tailscale; one network only) |
| **ZeroTier** | Private network | Devices in many places | Open Source + Paid | **MPL-2.0** core (an own controller has another licence: read it before business use) |
| **Consul** | Finds services, service mesh | Existing HashiCorp users | Source-Available + Paid | **⚠️ BUSL 1.1** (not needed for one app) |

## 3. Names and Attack Protection
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **BIND** | Name server | Internet providers, own names | Open Source | **MPL-2.0** (keep it updated; most projects use the DNS of Cloudflare or their cloud) |
| **PowerDNS** | Name server with database | Hosting companies | Open Source + Paid | **⚠️ GPL-2.0** (fine for use) |
| **CoreDNS** | Name server in Go | Inside Kubernetes | Open Source | **Apache-2.0** (few reasons outside Kubernetes) |
| **Pi-hole / AdGuard Home** | Name server that blocks adverts | Own office or home | Open Source | **⚠️ EUPL-1.2 / GPL-3.0** (not for customers) |
| **AWS Shield / Azure DDoS Protection** | Stops floods of traffic | Large public systems | Paid | Proprietary (the large plans are expensive; Cloudflare includes basic protection) |
