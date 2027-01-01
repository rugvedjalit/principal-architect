# Design (small project)

*One short file instead of four. Only "API and outside services" and "When it
grows" may be left out, with one line: "Not needed here: outside services (reason)".*

## 1. Parts and how they connect
| Part | Its job | Talks to |
|---|---|---|
| `<application>` | `<what it does here>` | `<database, outside services>` |

Flowchart: `docs/00-flow-2-system.svg`. Modules inside the application: `<list>`.

## 2. Decisions
| ID | We chose | Why | Runner-up and why not | Hard to undo? | Agreed by user in |
|---|---|---|---|---|---|
| `D1` | `<pick, licence, version>` | `<reason from a requirement or number>` | `<option: reason>` | `<yes/no>` | `<question id or plan>` |

## 3. Data
| Table | Main fields | Rules that must always hold | Kept for |
|---|---|---|---|
| `<name>` | `<fields>` | `<unique, never negative, one holder...>` | `<time, then deleted how>` |

Files and copies (from the data map; leave out what you do not have):

| File or copy | Checks and sizes made | Who may open it | Deleted or rebuilt how |
|---|---|---|---|
| `<photos>` | `<type, size limit, hidden data removed, 3 sizes>` | `<staff; link ends after 10 minutes>` | `<35 days after the record>` |

Times are stored in UTC and money in whole cents or paise.

## 4. Actions that must never go wrong
| Action | What could go wrong | How it is prevented |
|---|---|---|
| `<two people take the last item>` | `<sold twice>` | `<lock or unique rule in the database>` |

## 5. API and outside services
| Request | Who may use it | Covers | Limit |
|---|---|---|---|
| `<POST /v1/...>` | `<role>` | `<R1>` | `<per user>` |

| Outside service | Used for | If it is down | How to replace it |
|---|---|---|---|
| `<SMS provider>` | `<job>` | `<person sees ..., retried>` | `<other provider>` |

## 6. When it grows
| Sign (number) | Then do |
|---|---|
| `<over 200 requests/s or database CPU above 65%>` | `<next step>` |
