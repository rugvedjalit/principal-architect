# KB: Your Own Server: Virtual Machines, Backup, Access & Power

*Official links, licences, releases and support dates are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). "Main use" and advice are our judgement.* 
*Use locally via `scripts/lookup_kb.py --domain ownserver` — no web search needed.*

For people who run software on a server in their office, home, school or event site.

## 1. Run Virtual Machines
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Proxmox VE** | Virtualisation platform | Create and back up virtual machines from a web page on one or more servers | Open Source + Paid Support | **⚠️ AGPLv3** (free to use fully; #1 pick for a new own server; paid subscription is optional) |
| **KVM / libvirt** | Linux virtualisation | Virtual machines on an existing Linux server | Open Source | **⚠️ GPLv2 / LGPL** (fine to use; mostly command line) |
| **VMware ESXi / vSphere** | Virtualisation platform | Organisations that already have it | Commercial | Proprietary (licence rules and prices changed a lot after the Broadcom purchase; get a written quote) |
| **Microsoft Hyper-V** | Windows virtualisation | Servers already running Windows Server | Commercial (part of Windows) | Proprietary (included with Windows Server; the free stand-alone edition ended with 2019) |
| **XCP-ng** | Virtualisation platform | Alternative to VMware with central management | Open Source + Paid Support | **⚠️ GPLv2** (full web management needs Xen Orchestra) |

## 2. Operating System
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Ubuntu Server LTS** | Linux | Default system for a new virtual machine | Open Source + Paid Support | Mixed open licences (use an LTS release; switch on automatic security updates) |
| **Debian** | Linux | Very stable servers with few changes | Open Source | Mixed open licences (older package versions) |
| **Rocky Linux** | Linux (RHEL-compatible) | Software that asks for Red Hat compatibility | Open Source | Mixed open licences |
| **AlmaLinux** | Linux (RHEL-compatible) | Software that asks for Red Hat compatibility | Open Source | Mixed open licences |
| **Windows Server** | Windows | Software that only runs on Windows | Commercial | Proprietary (licence per core plus user licences) |

## 3. Containers on One Machine
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Docker Engine** | Container runtime | Run the app, database and proxy from one compose file | Open Source | **Apache-2.0** (Docker **Desktop** needs a paid plan in larger companies; the engine on Linux does not) |
| **Podman** | Container runtime | Containers without a central root service | Open Source | **Apache-2.0** (compose files may need small changes) |
| **Portainer CE** | Container web panel | See, restart and read logs without commands | Open Source + Paid | **Zlib** (never open it to the internet) |

## 4. Backup *(A Copy on the Same Server Is Not a Backup)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Proxmox Backup Server** | VM backup | Small, fast copies of whole virtual machines to a second machine | Open Source + Paid Support | **⚠️ AGPLv3** (put it on different hardware) |
| **restic** | File backup | Encrypted copies to another computer or cloud storage | Open Source | **BSD-2** (keep the password somewhere else, without it the backup is useless) |
| **BorgBackup** | File backup | Encrypted, space-saving copies over SSH | Open Source | **BSD-3** |
| **pgBackRest** | PostgreSQL backup | Restore the database to an exact minute | Open Source | **MIT** (test a restore; a dump alone cannot return to an exact minute) |
| **WAL-G** | PostgreSQL backup | Continuous database copies to S3-type storage | Open Source | **Apache-2.0** (command line) |
| **Veeam** | VM and server backup | Mixed VMware, Hyper-V, Proxmox and Windows sites | Free Edition + Paid | Proprietary (free edition has a workload limit) |

## 5. Reach It From Outside
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Cloudflare Tunnel** | Outgoing tunnel | Public https address **without a fixed IP or open ports** | Free + Paid | Proprietary service, **Apache-2.0** client (traffic passes through Cloudflare; check this for private health or legal data) |
| **Tailscale** | Private network | Staff and administrators reach the server from anywhere | Free Tier + Paid | **BSD-3** client, proprietary control service (not for the public). The free plan is for **non-commercial use only**; a business needs a paid plan |
| **WireGuard** | VPN | Own private network with no outside company | Open Source | **⚠️ GPLv2** (fine to use; needs one reachable address and key handling) |
| **DuckDNS** | Dynamic DNS | A name for a home connection whose address changes | Free | Free community service (does not work behind carrier-grade NAT, common on 4G/5G and some fibre; no uptime promise) |

## 6. https on a Local Network *(Phone Cameras and Installable Apps Need https)*
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Caddy (DNS challenge or internal CA)** | Web server with automatic https | Trusted https inside a building | Open Source | **Apache-2.0** (best: own a domain and use the DNS challenge, so phones trust it with no setup) |
| **step-ca** | Own certificate authority | Many internal services and devices | Open Source + Paid | **Apache-2.0** (every device must trust your root certificate) |
| **mkcert** | Test certificates | Trusted https on a developer's computer | Open Source | **BSD-3** (for development only; no release for years, still works) |

## 7. Watch It
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Uptime Kuma** | Up / down checks | Message on the phone when a site stops | Open Source | **MIT** (run it on a **different** machine) |
| **Netdata** | Live server charts | Processor, memory and disk at a glance | Open Source + Paid Cloud | **⚠️ GPLv3** (agent; dashboard has its own terms) |
| **Zabbix** | Full monitoring | Many servers, printers, switches and UPS units | Open Source + Paid Support | **⚠️ AGPLv3** (takes time to set up) |

## 8. Power, Disk and Internet Basics
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **UPS (battery)** | Hardware | Keeps server, router and switch alive in short cuts and shuts down safely | Paid (one time) | Not software (also connect the router; set up automatic shutdown; replace the battery every 3 to 5 years) |
| **RAID 1 / mirrored disks** | Hardware or ZFS | Keeps running when one disk dies | Free + second disk | Not software (**not a backup**: deletes and viruses are mirrored too) |
| **Second internet line (4G/5G)** | Connection | Keeps going when the main line fails | Paid (monthly) | Not software (test the switch-over before the real day) |
