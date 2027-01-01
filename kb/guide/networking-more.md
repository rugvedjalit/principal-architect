# Where, when and why: networking-more

One row for each tool in [`../networking-more.md`](../networking-more.md), which has the use, the price and the licence.

## 1. API Gateways and Web Servers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Tyk** | APIs for partners | Keys, limits and statistics | Much included in the free gateway; screen is paid |
| **KrakenD** | Before several services | One answer from many services | No database, so simple to scale; settings in files |
| **Gravitee** | Companies with many APIs | Partners order access themselves | Partners order and manage access themselves in a portal; heavy for one app, KrakenD is simpler |
| **Amazon API Gateway** | Before Lambda | Serverless on AWS | No server; ALB is cheaper with much traffic |
| **Google Apigee / Azure API Management** | Large companies | Many partners and contracts | Contracts, limits, statistics and portal for hundreds of partners; expensive, Tyk or Kong are enough for most |
| **Apache HTTP Server** | PHP hosting | .htaccess is needed | Settings per folder; Caddy or Nginx for new work |
| **Microsoft IIS** | Windows servers | Old ASP.NET apps | Part of Windows; new .NET runs on Linux too |
| **Nginx Proxy Manager** | Home, small servers | You want clicks, not files | Certificates by click; Caddy needs one short file |
| **Angie / freenginx** | Nginx users | You want another maker | Nearly the same as Nginx, made by former Nginx people; fewer users, so stay with Nginx without a reason |

## 2. Private Networks

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OpenVPN** | Old devices, strict networks | WireGuard is blocked or unknown | Gets through strict firewalls where WireGuard is blocked; slower and harder to set |
| **NetBird** | Staff networks | Like Tailscale, own server | Like Tailscale, but the control server can be your own and has a screen; smaller company |
| **Headscale** | Small teams | Tailscale apps without the company | Uses the good Tailscale apps; no official support |
| **ZeroTier** | Devices in many places | They must act like one local network | Carries all network kinds; WireGuard is faster |
| **Consul** | Many services | Services must find each other without Kubernetes | Works on plain servers; Kubernetes has it inside |

## 3. Names and Attack Protection

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **BIND** | Internet providers | You must run your own names | The reference; Cloudflare DNS is easier |
| **PowerDNS** | Hosting companies | Names come from a database | Names lie in a database, so programs can change them easily; BIND uses files |
| **CoreDNS** | Kubernetes | Comes with it | Small, and already inside Kubernetes, where it gives services their names; you rarely install it by hand |
| **Pi-hole / AdGuard Home** | Office, home | Block adverts for all devices | One place for all; not for customers |
| **AWS Shield / Azure DDoS Protection** | Large public systems | Attacks cost much money | Help from the cloud's team; Cloudflare is cheaper |
