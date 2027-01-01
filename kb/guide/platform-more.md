# Where, when and why: platform-more

One row for each tool in [`../platform-more.md`](../platform-more.md), which has the use, the price and the licence.

## 1. Cloud Companies

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Amazon Web Services (AWS)** | Companies of any size | You need special services or certificates | Most services and regions, Mumbai too; hardest prices |
| **Microsoft Azure** | Companies with Microsoft | Microsoft contract and login exist | Fits Windows and Microsoft 365 |
| **Google Cloud** | Data, AI, containers | BigQuery or Cloud Run fit | Simplest containers and strong data tools; fewer partners than AWS |
| **Oracle Cloud** | Oracle databases, tests | Oracle is used, or a free server helps | Large free server; fewer users and guides |
| **OVHcloud / Scaleway / IONOS** | European companies | Data must stay with a European company | Not under US companies; fewer services |
| **E2E Networks / Yotta** | Indian companies | Data in India, graphics cards | Indian company and bill; fewer services |
| **Hostinger / Contabo** | Small sites | Very small budget | Very low price; weaker support and speed promises |
| **Alibaba Cloud / Tencent Cloud** | Users in China | You serve China | Fast inside China; permit needed |
| **Linode (Akamai)** | Small and middle apps | Simple servers | Clear prices, same class as DigitalOcean |

## 2. App Hosting

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Heroku** | Existing apps | Only when it already runs | Was the simplest; Render and Railway do the same today |
| **Northflank** | Teams with several services | Apps, jobs and databases together | More control than Render, can run in your cloud; smaller company |
| **Firebase App Hosting** | Next.js or Angular with Firebase | Firebase is used | All in one Google place; Vercel is stronger for Next.js |
| **AWS Amplify** | Web apps on AWS | You must stay on AWS | Easy start on AWS; harder to leave than containers |
| **AWS App Runner** | Only for customers who already use it | Until moved to ECS with Fargate | Was the simplest container service of AWS; no new customers, so use ECS or Google Cloud Run |
| **Azure App Service** | Web apps on Azure | .NET app without containers | Simple for .NET; Container Apps scale to zero |
| **CapRover** | One small server | Already there | Easy with ready apps; Coolify is more active |
| **Dokku** | One small server | You like the command line | Smallest Heroku of your own; no screen |
| **OpenFaaS / Knative** | Kubernetes | Many small functions, cluster is there | Lambda without AWS; not without Kubernetes |

## 3. Containers and Kubernetes

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Kubernetes** | Large companies | Many services and a platform team | Repairs and scales by itself, runs everywhere; Compose is enough for one app |
| **Docker Swarm** | Two to five servers | You know Compose and want fail-over | Far easier than Kubernetes; few new functions |
| **Talos Linux** | Servers of a Kubernetes cluster | You run own clusters | Nothing to log in to, so less to attack; new habits |
| **Rancher** | Several clusters | Three or more clusters | One screen for all; not for one cluster |
| **Red Hat OpenShift** | Banks, government | Contract and support are required | Safety rules ready; high price |
| **Helm** | Kubernetes | Installing ready software | Most software has a Helm package; Kustomize for own apps |
| **Kustomize** | Kubernetes | Small differences test and live | No template language; inside kubectl already |
| **KEDA** | Kubernetes | Workers must follow a queue | Scales to zero, normal Kubernetes scaling does not |
| **Karpenter** | Kubernetes on AWS or Azure | Load changes much | Picks fitting servers faster than the old autoscaler |
| **cert-manager** | Kubernetes | Public addresses | Certificates renew by themselves |
| **Ingress-NGINX** | Only old Kubernetes clusters | Move now, it is the open door of the cluster | Not better any more: no security fixes since March 2026; use Envoy Gateway, Traefik or Cilium |
| **Envoy Gateway** | Kubernetes | New cluster needs a way in | Follows the new official Gateway API; replaces Ingress-NGINX |
| **Harbor** | Companies with own servers | Images may not be outside | Scans and rights included; GitHub's store is easier |
| **containerd** | Under Kubernetes | Your platform needs it | Small engine; people use Docker on top |
| **BuildKit / Buildpacks** | Build servers | Images build slowly (BuildKit), no Dockerfile wanted (Buildpacks) | Keeps finished parts; comes with Docker |
| **Kaniko** | Only old build servers | Until moved to BuildKit | Built images without Docker rights; archived in 2025, BuildKit does this today |

## 4. Describe and Set Up Servers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **AWS CloudFormation / CDK** | AWS only | The whole company is on AWS | New AWS functions early; OpenTofu works with all clouds |
| **SST** | TypeScript apps on AWS | Small team without cloud expert | Much shorter than CDK; small maker |
| **Crossplane** | Platform teams | Kubernetes should also make databases and clouds | One way for all; only with Kubernetes skill |
| **Terragrunt** | Many environments with Terraform | The same settings repeat often | Less repeating; another tool to learn |
| **Packer** | Many equal servers | Servers start from a ready picture | Start is quick and equal; containers solve it for apps |
| **Vagrant** | Existing test machines | Tests need a whole system | Whole machines, containers cannot; slower |
| **Puppet / Chef** | Large companies | Already there | Keeps thousands of servers equal; Ansible is easier |
| **Salt** | Very many servers | Commands to thousands at once | Very fast; fewer users than Ansible |
| **NixOS / Nix** | Developers who need exact copies | "Works on my machine" must end | Exactly the same everywhere; hard to learn |
| **Cloudflare Workers tools (Wrangler)** | Cloudflare apps | You use Workers | The official tool; nothing else |

## 5. Code Hosts and Build Servers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **GitHub** | Code of any project | No rule against it | Largest community, builds and checks included |
| **GitLab** | Companies with own servers | Code, builds and plans in one house | Most complete in one program; heavy |
| **Gitea** | Small teams, own server | Code must stay inside | Runs on a tiny server, GitLab cannot |
| **Forgejo** | Small teams, own server | You want a non-profit maker | Like Gitea, led by the community |
| **Bitbucket** | Companies with Jira | Jira is the centre | Close to Jira; otherwise GitHub |
| **Azure DevOps** | Microsoft companies | Boards and builds already there | Good boards and tests; GitHub gets the new functions |
| **Jenkins** | Companies with special builds | Own hardware or old systems | Can do anything; costs care, GitHub Actions does not |
| **CircleCI** | Teams with many builds | Speed of builds matters | Fast and good caching; GitHub Actions is already there |
| **Buildkite** | Large teams | Builds must run on own machines | Screen outside, code inside; you care for machines |
| **TeamCity** | .NET and Java companies | Complex chains of builds | Strong for big builds; own server |
| **Drone / Harness** | Existing users | Already there | Simple container steps; Woodpecker is the free follower |
| **Dagger** | Builds in code | Build files are long and cannot be tried at home | Runs the same on laptop and server; one more idea |
| **Argo Rollouts** | Kubernetes | A bad version must hurt few users | Goes back by itself; not without Kubernetes |
| **Fastlane** | Phone apps | Releases every week | Uploads and pictures by machine; breaks when stores change |
| **Expo EAS / Codemagic** | Phone apps | No Mac in the house | Builds iPhone apps in the cloud; price per build |
| **Visual Studio App Center** | Nowhere any more | Closed since March 2025 | Not available; use Expo EAS, Codemagic or Firebase |

## 6. Ready Backends

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Supabase** | Web and phone apps of small teams | You want backend and SQL at once | PostgreSQL below, so you can leave; Firebase is harder to leave |
| **Firebase** | Phone apps | First version, live data, notifications | Very quick for phones; no SQL |
| **Appwrite** | Web and phone apps | You want this on your own server | Easy to host yourself; not plain PostgreSQL for you |
| **Convex** | Live TypeScript apps | Screens must always be fresh | Live without extra work; own database, hard to leave |
| **Nhost** | Apps with GraphQL | You want PostgreSQL and Hasura ready | GraphQL at once; Supabase is larger |
| **Parse Platform** | Existing Parse apps | Only when it already runs | Own server and proven; few new users |
| **AWS AppSync** | Live apps on AWS | GraphQL and AWS are set | No server for live data; only AWS |
