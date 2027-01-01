# Where, when and why: hosting-compute-cicd

One row for each tool in [`../hosting-compute-cicd.md`](../hosting-compute-cicd.md), which has the use, the price and the licence.

## 1. Self-Hosted PaaS, Orchestrators & VPS Providers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Coolify** | One or a few own servers | You want easy deploys without cloud prices | Most ready apps and a full screen; heavier than Kamal |
| **Dokploy** | One or a few own servers | You already use Docker Compose | Lighter than Coolify; fewer ready apps |
| **Kamal** | Own servers, teams that like the command line | You want deploys without standstill and no extra screen | Nothing runs on the server besides your app; Coolify is friendlier |
| **Docker Compose** | Every developer computer and single servers | App, database and proxy run on one machine | One file shows everything; Kubernetes is not needed for this |
| **k3s / HashiCorp Nomad** | Three or more own servers | One server is proven not enough and you need fail-over | Much lighter than full Kubernetes; still needs somebody who knows it |
| **Hetzner Cloud / Bare Metal** | Apps with steady load in Europe, USA, Singapore | Price matters and somebody can look after Linux | Much computer for little money; fewer ready services than AWS |
| **DigitalOcean / Vultr / Linode** | Small and middle apps, also in India | You want clear monthly prices | Easier than AWS, Bangalore region exists; fewer services |

## 2. Managed PaaS, Serverless & Cloud Containers

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Railway / Render** | First versions and small products | No one wants to look after servers | Fastest start with database; more expensive than an own server later |
| **Fly.io** | Apps with users in several countries | Waiting time over long distances hurts | Runs near the users; databases need more care than on Render |
| **Vercel / Netlify** | Next.js, Astro and other websites | Public website with many small changes | Preview for each change; watch the bill, an own server is cheaper at high traffic |
| **Cloudflare Pages / Workers** | Public sites and small APIs worldwide | Traffic comes in waves and code is light | Starts at once and very low price; not every Node package works |
| **Google Cloud Run** | Containers of any language | Load goes up and down, also to zero | Less work than Kubernetes and any language, unlike Workers |
| **AWS ECS (Fargate)** | Business apps on AWS | You need containers in a private AWS network | No servers and no Kubernetes; more set-up than Cloud Run |
| **AWS Lambda** | Small jobs: after upload, every night, webhooks | Work is short and comes now and then | Costs nothing when idle; for steady traffic a server is cheaper and simpler |
| **Azure Container Apps** | Containers on Azure | The company uses Azure | Scales with queue length without Kubernetes work |
| **EKS / GKE / AKS / DOKS** | Large companies | Many teams, many services, own platform people | The cloud runs the difficult part of Kubernetes; still too much for one app |

## 3. Infrastructure as Code (IaC) & CI/CD Pipelines

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **OpenTofu** | Cloud set-up of any company | More than a few cloud parts, or test and live must be equal | Open licence, same files as Terraform |
| **Terraform** | Companies that already use it | Existing files and paid Terraform cloud | Most guides and trained people, free for your own servers; OpenTofu does the same with a truly open licence |
| **Pulumi** | Developer teams | Your team prefers TypeScript or Python to a new language | Real programming language; fewer examples than Terraform |
| **Ansible** | Own Linux servers | The same set-up on two or more servers | Needs nothing on the server, Puppet does; not for creating cloud parts |
| **GitHub Actions** | Projects on GitHub | Always, from the first week | Already there and many ready steps; Jenkins needs its own server |
| **GitLab CI / Woodpecker CI / Gitea Actions** | Own code hosts | Code may not be on GitHub | Runs in your own house; you look after it |
| **ArgoCD / Flux** | Kubernetes clusters | Several people change several clusters | The cluster always equals the files in git; useless without Kubernetes |
