# Where, when and why: own-server-virtualization

One row for each tool in [`../own-server-virtualization.md`](../own-server-virtualization.md), which has the use, the price and the licence.

## 1. Run Virtual Machines

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Proxmox VE** | Own server in office or data centre | Several systems on one machine | Screen, backup and cluster are free; VMware now costs much more |
| **KVM / libvirt** | Linux servers | One or two virtual machines, no screen needed | Already part of Linux and very fast; Proxmox uses it too and adds a screen, backup and clusters |
| **VMware ESXi / vSphere** | Companies that already have it | Trained staff and contract exist | Very mature; prices went up, so compare Proxmox |
| **Microsoft Hyper-V** | Windows Server rooms | You already pay for Windows Server | No extra licence; Proxmox for mixed systems |
| **XCP-ng** | Companies leaving VMware | Many hosts with central care | Close to the VMware way of working; Proxmox has the larger community |

## 2. Operating System

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Ubuntu Server LTS** | Most servers | No special demand | Most guides and long updates; Debian is calmer |
| **Debian** | Servers that should rarely change | Stability over new versions | Few surprises and no company behind it; packages are older than Ubuntu |
| **Rocky Linux** | Software made for Red Hat | The maker names Red Hat as needed | Red Hat compatible without fee; same job as AlmaLinux |
| **AlmaLinux** | Software made for Red Hat | The maker names Red Hat as needed | Red Hat compatible without fee; same job as Rocky Linux |
| **Windows Server** | Windows-only programs, company login | The program does not run on Linux | Only choice for such programs; licence cost |

## 3. Containers on One Machine

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Docker Engine** | Any Linux server | You run apps in containers | Same on laptop and server; Podman if no root service is allowed |
| **Podman** | Red Hat style servers | Rules forbid a central root service | Safer by design than Docker; fewer guides |
| **Portainer CE** | Own server with containers | Somebody without command line looks after it | Shows all on a page; Coolify also deploys your code |

## 4. Backup *(A Copy on the Same Server Is Not a Backup)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Proxmox Backup Server** | Second machine beside Proxmox | You run Proxmox | Stores only changes, so small and quick; only for Proxmox |
| **restic** | Files and database dumps of any server | You need a copy outside the house | Encrypts and sends to nearly any storage; Borg needs SSH |
| **BorgBackup** | Linux servers with a second server | The second place has SSH | Saves much space; restic knows more cloud storage |
| **pgBackRest** | PostgreSQL with important data | Losing a day of data is not acceptable | Goes back to an exact minute, a nightly dump cannot |
| **WAL-G** | PostgreSQL in the cloud | Copies go to S3 storage | Simple with cloud storage; pgBackRest checks more |
| **Veeam** | Companies with mixed systems | One tool for VMware, Windows and Proxmox | Brings back a single file or mail from a whole machine copy with ease; paid, Proxmox Backup Server is free |

## 5. Reach It From Outside

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Cloudflare Tunnel** | Own server without a fixed address | The line has no public IP or ports must stay closed | No router change; traffic goes through Cloudflare |
| **Tailscale** | Staff devices | People work from many places | Ready in minutes, no router work; control is with a company |
| **WireGuard** | Own private network | No outside company allowed | Free and very fast; you hand out keys yourself |
| **DuckDNS** | Home or test servers | The address of the line changes | Free name; a tunnel is better behind shared addresses |

## 6. https on a Local Network *(Phone Cameras and Installable Apps Need https)*

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Caddy (DNS challenge or internal CA)** | Apps inside a building | Phone cameras or installable apps need https | Real certificate without opening the server to the internet |
| **step-ca** | Larger internal networks | Many internal services need certificates | Gives and renews them by itself; Caddy is enough for one app |
| **mkcert** | Developer computer | Testing with https | One command gives your own computer a trusted certificate, no browser warning; never for real users, they need Let's Encrypt |

## 7. Watch It

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Uptime Kuma** | On another machine than the app | Every live system | Free alarm in minutes; Zabbix for whole networks |
| **Netdata** | On each server | You want to see why a server is slow | Shows everything right after install; Prometheus keeps longer |
| **Zabbix** | Offices and server rooms | Many devices, printers, switches | Knows network devices; too big for one app |

## 8. Power, Disk and Internet Basics

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **UPS (battery)** | Under every own server | Always with an own server | Stops broken disks and databases at power cuts |
| **RAID 1 / mirrored disks** | In every own server | Always with an own server | Work goes on when a disk dies; you still need a backup |
| **Second internet line (4G/5G)** | Shops, clinics, camps | People cannot work without the net | Cheap safety compared with a lost day |
