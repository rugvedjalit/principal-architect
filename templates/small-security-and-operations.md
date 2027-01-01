# Security and operations (small project)

## 1. Who may do what
| Role | Can | Cannot |
|---|---|---|
| `<role>` | `<actions>` | `<actions>` |

Login method, session length, and how the first administrator is created: `<...>`.

## 2. Protecting data
- Private data stored: `<list>`. Deleted after: `<time, by which job>`.
- Secrets: `<where>`. The system refuses to start without them.
- Main attacks considered: `<guessing passwords, reading another person's record,
  fake requests>` and what stops each: `<...>`.
- Law to confirm with a lawyer: `<country and law>`.

## 3. Server and start
| Item | Value |
|---|---|
| Runs on | `<approved place>` |
| Size | `<vCPU, GB memory, GB disk>` |
| Address and https | `<how people reach it>` |
| Start / stop / update | `<exact commands>` |

## 4. Cost
| Item | Per month | Source and date |
|---|---|---|
| `<item>` | `<low to high>` | `<price page or estimate, date>` |

## 5. Backup and recovery
- What, how often, and where (a different place from the server): `<...>`.
- At most `<minutes>` of work lost; back within `<time>`.
- Restore commands: `<exact commands>`. Last restore test: proof `<id>`.

## 6. When something breaks
| What you see | Do this |
|---|---|
| `<the site does not open>` | `<steps>` |
| `<disk nearly full>` | `<steps>` |
| `<internet or power is gone>` | `<paper or offline steps>` |

Who is called first: `<role>`. How they are told: `<check or alert>`.
