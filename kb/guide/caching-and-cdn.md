# Where, when and why: caching-and-cdn

One row for each tool in [`../caching-and-cdn.md`](../caching-and-cdn.md), which has the use, the price and the licence.

## 1. Popular In-Memory Key-Value Caches

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Valkey** | Between the app and the database; sessions, limits, job queues | The same data is read many times, or several app servers must share sessions | Works like Redis with a free licence; more data types than Memcached |
| **Redis** | Same places as Valkey | You already run it, or need a feature only newer Redis has | Best known, most guides; but the licence is stricter than Valkey |
| **Memcached** | Cache for ready pages and query results | You only need to keep simple values for a short time | Simpler than Valkey and uses all processor cores; but loses everything at restart |
| **Garnet (Microsoft)** | Cache in .NET and Azure systems | One cache server is too slow and your team knows .NET | Uses many cores where Redis mostly uses one; far fewer users than Valkey |
| **Dragonfly** | One very large cache server | A single Valkey is proven too small and you do not want a cluster | One big machine instead of a cluster; but not open source |
| **KeyDB** | Existing KeyDB set-ups | Only when it already runs | Was faster than old Redis by using more cores; today Valkey has more activity |
| **Aerospike** | Advertising, fraud checks, very large key-value data | Answers in about a millisecond from more data than fits in memory | Keeps data on fast disks, cheaper than all in memory; harder than Valkey |
| **Upstash Redis** | Vercel, Cloudflare Workers and other serverless apps | There is no server on which a cache could run | Pay per request and reached over HTTP; at high traffic an own Valkey is cheaper |
| **Amazon ElastiCache** | Apps on AWS | You need a shared cache and do not want to look after it | AWS repairs and updates it; costs more than Valkey on your own server |
| **Google Cloud Memorystore** | Apps on Google Cloud | You need a shared cache without own care | Private to your Google network; no reason to use it from another cloud |
| **Azure Managed Redis** | Apps on Azure | You need a shared cache without own care | Fits Azure login and network; no reason to use it from another cloud |

## 2. Local In-Process & Distributed In-Memory Data Grids (JVM / Go / Rust / Node)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Caffeine** | Inside one Java program | The same few things are read very often | Faster than any cache over the network, no extra server; each server has its own copy |
| **Ehcache** | Inside Java business programs, with Hibernate | The framework expects a standard Java cache, or the cache must spill to disk | More storage levels than Caffeine; Caffeine is simpler and faster for plain use |
| **Hazelcast** | Java systems with several servers | Servers must share data and work in memory | Cache and calculations in one; much heavier than Valkey |
| **Apache Ignite** | Large Java data systems | Very much data must be searched with SQL in memory | SQL over memory, which Valkey cannot do; needs specialists |
| **Infinispan** | Quarkus, WildFly and Keycloak systems | You already use Red Hat Java tools | Fits these tools best; outside them Valkey is easier |
| **Apache Geode** | Existing large Java systems | Only when it already runs | Strong copies between servers; few new users, Hazelcast has more help |
| **Oracle Coherence** | Oracle and WebLogic systems | The company already pays Oracle | Deep link to Oracle products; no reason without them |
| **Ristretto / Otter (Go)** | Inside one Go program | Hot data is read thousands of times a second | Safe when many parts read and write at once, a plain Go map is not; limits its own size and needs no extra server |
| **Moka (Rust)** | Inside one Rust program | Hot data is read very often | Limits size and age by itself; no extra server |
| **lru-cache (Node/TS)** | Inside one Node.js program | A few hundred hot items, one or two servers | No extra server and answers at once; use Valkey when several servers must agree |

## 3. HTTP Reverse Proxy Caches & CDNs (Edge Cache)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Varnish / Vinyl Cache** | In front of websites with much public traffic | Most visitors see the same pages and the CDN is not enough | Finer rules than Nginx cache; one more program to run |
| **Nginx Proxy Cache** | In front of the app on your own server | You already run Nginx and have public pages | Nothing new to install; fewer rules than Varnish |
| **Apache Traffic Server** | Large networks and internet providers | You build your own delivery network | Made for huge traffic; Nginx or Varnish is easier for everyone else |
| **Cloudflare CDN** | In front of any public website or app | The site is public | Free start, attack protection included; more in one place than CloudFront |
| **Amazon CloudFront** | In front of apps and files on AWS | Everything else is on AWS | Close link to S3 and AWS rights; Cloudflare or Bunny is often cheaper |
| **Fastly** | News, shops and media with much traffic | Changed content must disappear everywhere within a second | Clears pages very fast and allows own code; costs more than Cloudflare |
| **Bunny.net CDN** | Photos, videos and downloads | Traffic is large and the bill matters | Simple and low price per GB; fewer extras than Cloudflare |
| **Google Cloud CDN** | In front of apps on Google Cloud | The app already uses Google's load balancer | One switch in the same console; no reason outside Google |
| **Akamai** | Very large companies, TV, banks | Contract, worldwide reach and personal support are required | Very wide network; far too much for small and middle systems |
