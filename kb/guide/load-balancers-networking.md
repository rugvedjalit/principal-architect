# Where, when and why: load-balancers-networking

One row for each tool in [`../load-balancers-networking.md`](../load-balancers-networking.md), which has the use, the price and the licence.

## 1. L7 Reverse Proxies, Load Balancers & API Gateways

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Caddy** | In front of apps on your own server | One to a few servers | Gets https certificates by itself, Nginx needs extra steps |
| **Nginx** | In front of apps, files and caches | You need special rules or already know it | Known everywhere and very fast; more to set than Caddy |
| **HAProxy** | In front of several app or database servers | Spreading load is the main job | Best health checks and balancing; does not serve files |
| **Traefik** | Docker and Kubernetes servers | Containers come and go often | Finds new containers by itself; Caddy is simpler for fixed apps |
| **Envoy** | Inside large service networks | Many services with gRPC | Richest rules and measurements; too complex by hand for small systems |
| **Kong Gateway / Apache APISIX** | In front of APIs for partners | Keys, limits and statistics per customer | Ready add-ons for APIs; Caddy or Nginx is enough for your own app |
| **AWS ALB** | In front of apps on AWS | Two or more app servers or containers | No care and close to ECS; costs money all day |
| **GCP Cloud Load Balancing** | In front of apps on Google | Users in several regions | One address for the whole world; only for Google Cloud |
| **Azure Application Gateway** | In front of apps on Azure | Web apps that need an attack filter | Filter and https in one; only for Azure |

## 2. L4 Transport Load Balancers & Global Edge (GSLB / Anycast)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **AWS NLB / GCP Passthrough NLB** | Games, sensors, non-web traffic | Traffic is not normal web traffic, or is huge | Passes data on without reading it, so very fast; no path rules |
| **IPVS / LVS + Keepalived** | Own server rooms | Two servers must share one address | Takes over within seconds without paid devices; needs network knowledge |
| **Katran (Meta)** | Companies with their own worldwide network | Only at extreme traffic | Handles huge packet rates; nobody else needs it |
| **Cloudflare Load Balancing / Spectrum** | Before servers in several places | One place may fail | Works across any hosts, AWS ALB only inside AWS |
| **AWS Route 53** | Names of systems on AWS | Send users to a healthy or near region | Checks health while answering names; Cloudflare DNS is free for simple use |

## 3. Database Load Balancers & Connection Poolers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **PgBouncer** | Between app and PostgreSQL | More than about 50 connections, or serverless code | Small and proven; the first choice before PgCat |
| **PgCat / Odyssey** | Between app and busy PostgreSQL servers | PgBouncer is proven too small, or reads must go to copies (PgCat) | PgCat splits reads and writes by itself, Odyssey uses many processor cores, PgBouncer does neither; fewer users |
| **Supavisor** | Services with many customers' databases | Thousands of small databases | Made for very many customers; PgBouncer for one |
| **ProxySQL** | Between app and MySQL | Reads go to copies or too many connections | The PgBouncer of MySQL with more rules |
| **AWS RDS Proxy** | Between Lambda and RDS | Lambda opens too many connections | No server to run; PgBouncer is cheaper on own servers |

## 4. Private Networking, VPN & Service Mesh

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **WireGuard / Tailscale** | Staff way to servers and databases | Admin pages must not be public | Tailscale is ready in minutes, WireGuard needs no company; both safer than open ports |
| **Cloudflare Tunnel** | Own server without a fixed address | The line has no public IP or ports must stay closed | No router change; traffic goes through Cloudflare |
| **Cilium / Istio / Linkerd** | Large Kubernetes clusters | Traffic between services must be encrypted and steered | Does it without changing code; Linkerd is the lightest |
