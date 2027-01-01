# KB: More Clouds, Containers, Build Servers and Ready Backends

*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.*
*Use locally via `scripts/lookup_kb.py --domain hosting -q <word>` — no web search needed.*

The first choices are in [hosting-compute-cicd.md](./hosting-compute-cicd.md). Start there. Come here when the team knows another tool, an existing system uses it, or a measured need asks for it.

**STOPPED**, **ENDING** and **QUIET** mean: never for a new system. Show the user one pick and one runner-up in plain words, never this list.

## 1. Cloud Companies
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Amazon Web Services (AWS)** | Cloud | The widest choice of services and regions | Paid | Proprietary (set a spending alarm on the first day) |
| **Microsoft Azure** | Cloud | Companies with Microsoft contracts | Paid | Proprietary (complex prices) |
| **Google Cloud** | Cloud | Data, AI and containers | Paid | Proprietary (set a spending alarm on the first day) |
| **Oracle Cloud** | Cloud | Oracle databases; a large free server | Free Tier + Paid | Proprietary (free servers can be taken back when idle) |
| **OVHcloud / Scaleway / IONOS** | European clouds | Data that must stay with European companies | Paid | Proprietary (fewer ready services than the big three) |
| **E2E Networks / Yotta** | Indian clouds | Data in India, rented graphics cards | Paid | Proprietary (fewer ready services) |
| **Hostinger / Contabo** | Low-price servers | Small projects | Paid | Proprietary (read what support and backup include) |
| **Alibaba Cloud / Tencent Cloud** | Chinese clouds | Users in China | Paid | Proprietary (a website in China needs a local permit) |
| **Linode (Akamai)** | Simple cloud servers | Small and middle systems | Paid | Proprietary (fewer services than the big three) |

## 2. App Hosting
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Heroku** | App platform | Existing apps | Paid | Proprietary (since February 2026 only kept running, no new features: Render or Railway for new work) |
| **Northflank** | App platform | Apps, jobs and databases in one place | Free Tier + Paid | Proprietary (smaller company) |
| **Firebase App Hosting** | App platform from Google | Next.js and Angular with Firebase | Free Tier + Paid | Proprietary (tied to Google) |
| **AWS Amplify** | App platform | Web apps on AWS | Paid | Proprietary (harder to leave) |
| **AWS App Runner** | App platform | None for new work | Paid | Proprietary (**ENDING: AWS takes no new customers**; use ECS with Fargate) |
| **Azure App Service** | App platform | .NET and other apps on Azure | Paid | Proprietary (price per server, all day) |
| **CapRover** | App platform on your server | One small server | Open Source | **Apache-2.0** (quieter than Coolify and Dokploy) |
| **Dokku** | App platform on your server | One server, Heroku style | Open Source | **MIT** (command line only) |
| **OpenFaaS / Knative** | Functions on own Kubernetes | Companies that already run Kubernetes | Open Source + Paid | **Apache-2.0** for Knative; OpenFaaS free version is limited |

## 3. Containers and Kubernetes
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Kubernetes** | Runs containers on many servers | Many services, several teams, proven need | Open Source | **Apache-2.0** (too much for one app: Docker Compose or Kamal first) |
| **Docker Swarm** | Runs containers on a few servers | Simple, 2 to 5 servers | Open Source | **Apache-2.0** (few new features) |
| **Talos Linux** | System only for Kubernetes | Safe own clusters | Open Source | **MPL-2.0** (no login shell: new way of working) |
| **Rancher** | Manages several Kubernetes clusters | Companies with many clusters | Open Source + Paid | **Apache-2.0** (one more system to look after) |
| **Red Hat OpenShift** | Kubernetes with company support | Banks and government | Paid | Proprietary (expensive) |
| **Helm** | Packages for Kubernetes | Installing ready software on Kubernetes | Open Source | **Apache-2.0** (read the settings before you install) |
| **Kustomize** | Settings for Kubernetes without templates | Small differences between test and live | Open Source | **Apache-2.0** (Kubernetes only) |
| **KEDA** | Scales by queue length | Workers on Kubernetes | Open Source | **Apache-2.0** (Kubernetes only) |
| **Karpenter** | Adds and removes servers for Kubernetes | Large clusters on AWS or Azure | Open Source | **Apache-2.0** (cloud only) |
| **cert-manager** | https certificates on Kubernetes | Every cluster with public addresses | Open Source | **Apache-2.0** (outside Kubernetes Caddy does this) |
| **Ingress-NGINX** | Way in for Kubernetes | None: move away | Open Source | **Apache-2.0** (**STOPPED: no security fixes since March 2026**; use the Gateway API with Envoy Gateway, Traefik or Cilium) |
| **Envoy Gateway** | Way in for Kubernetes (Gateway API) | New clusters | Open Source | **Apache-2.0** (Kubernetes only) |
| **Harbor** | Own image store | Private images with scans and rights | Open Source | **Apache-2.0** (a system of its own; small teams use the store of their code host) |
| **containerd** | Container engine | Inside Kubernetes and Docker | Open Source | **Apache-2.0** (you rarely use it directly) |
| **BuildKit / Buildpacks** | Builds images | Fast image builds | Open Source | **Apache-2.0** (comes with Docker) |
| **Kaniko** | Builds images inside Kubernetes | None: move away | Open Source | **Apache-2.0** (**STOPPED: archived by Google in 2025**; use BuildKit) |

## 4. Describe and Set Up Servers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **AWS CloudFormation / CDK** | Describes AWS systems | Companies only on AWS | Open Source | **Apache-2.0** for CDK (AWS only) |
| **SST** | Describes AWS apps (TypeScript) | TypeScript teams on AWS | Open Source | **MIT** (small team) |
| **Crossplane** | Describes clouds from Kubernetes | Platform teams | Open Source | **Apache-2.0** (needs Kubernetes knowledge) |
| **Terragrunt** | Keeps many Terraform set-ups in order | Many environments | Open Source | **MIT** (one more layer) |
| **Packer** | Builds server images | Many equal servers | Source-Available + Paid | **⚠️ BUSL 1.1** (fine for own use) |
| **Vagrant** | Test machines on your computer | Existing set-ups | Open Source | **MIT** again since 2026, versions from 2023 to 2025 were BUSL ⚠️ (containers now do most of this) |
| **Puppet / Chef** | Keeps many servers equal | Existing large companies | Open Source + Paid | **Apache-2.0** (for new work use Ansible; finished packages of both need a licence) |
| **Salt** | Keeps many servers equal | Very many servers | Open Source | **Apache-2.0** (smaller community than Ansible) |
| **NixOS / Nix** | System described in files | Exactly repeatable machines | Open Source | **⚠️ LGPL-2.1** (hard to learn) |
| **Cloudflare Workers tools (Wrangler)** | Sets up Cloudflare apps | Apps on Cloudflare | Open Source | **Apache-2.0** (Cloudflare only) |

## 5. Code Hosts and Build Servers
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **GitHub** | Code host | The usual choice | Free Tier + Paid | Proprietary (protect the main branch and use two-step login) |
| **GitLab** | Code host with build server | Everything in one place, own server possible | Open Source + Paid | **MIT** for the community version (needs a strong server) |
| **Gitea** | Small own code host | One small server | Open Source | **MIT** (look after updates yourself) |
| **Forgejo** | Small own code host | Like Gitea, run by a non-profit group | Open Source | **⚠️ GPL-3.0** (fine for own use) |
| **Bitbucket** | Code host from Atlassian | Companies with Jira | Free Tier + Paid | Proprietary (few reasons without Jira) |
| **Azure DevOps** | Code, boards and builds | Microsoft companies | Free Tier + Paid | Proprietary (GitHub gets most new features) |
| **Jenkins** | Build server | Existing builds, full control | Open Source | **MIT** (needs regular care; old add-ons are a risk) |
| **CircleCI** | Build service | Fast builds without own server | Free Tier + Paid | Proprietary (price per minute) |
| **Buildkite** | Build service on your machines | Large builds | Free Tier + Paid | Proprietary (you run the machines) |
| **TeamCity** | Build server from JetBrains | .NET and Java companies | Free Tier + Paid | Proprietary (free for small use) |
| **Drone / Harness** | Build server | Existing users | Open Source + Paid | **Apache-2.0** (free development moved on: Woodpecker is the open follower) |
| **Dagger** | Build steps as code | The same build on laptop and server | Open Source | **Apache-2.0** (young way of working) |
| **Argo Rollouts** | Careful releases on Kubernetes | New version for few users first | Open Source | **Apache-2.0** (Kubernetes only) |
| **Fastlane** | Builds and uploads phone apps | App Store and Play Store releases | Open Source | **MIT** (settings break after store changes) |
| **Expo EAS / Codemagic** | Builds phone apps as a service | No Mac needed | Free Tier + Paid | Proprietary (free builds are limited) |
| **Visual Studio App Center** | Phone app builds and crash reports | None: move away | Paid | Proprietary (**STOPPED: closed on 2025-03-31**; use Expo EAS, Codemagic or Firebase) |

## 6. Ready Backends
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Supabase** | Backend on PostgreSQL | Login, database, files and live data at once | Open Source + Paid Cloud | **Apache-2.0** (switch on and test the row rules for every table) |
| **Firebase** | Backend from Google | Phone apps, quick start | Free Tier + Paid | Proprietary (hard to leave; test the security rules) |
| **Appwrite** | Backend, own server possible | Web and phone apps with an own server | Open Source + Paid Cloud | **BSD-3** (smaller community than Supabase) |
| **Convex** | Live backend in TypeScript | Live apps by small TypeScript teams | Open Source + Paid Cloud | **⚠️ FSL** (own way of working: hard to leave) |
| **Nhost** | Backend on PostgreSQL and GraphQL | GraphQL teams | Open Source + Paid Cloud | **MIT** (small company) |
| **Parse Platform** | Ready backend (Node) | Existing Parse apps | Open Source | **Apache-2.0** (few new users) |
| **AWS AppSync** | Live GraphQL service | AWS apps | Paid | Proprietary (AWS only) |
