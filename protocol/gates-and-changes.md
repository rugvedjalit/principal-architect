# Gates, changes and the project record

## 1. What opens a gate

| Gate | Show the user | Opens when |
|---|---|---|
| **scope** | What is in, later, out; which items are your idea; what you assumed | They agree, or correct it and then agree |
| **plan** | The plan pack and the clickable preview | They agree after seeing it |
| **launch** | Requirement tick list, verdict, what was not tested | They accept it |

For each gate:

1. `project.py check --gate <gate> --ready`. Fix every line it prints.
2. Show the result in the chat in plain language, with links to the files.
3. Ask one clear question: "Is this right? Shall I continue?"
4. **End your turn.** Do not start the next step "while waiting".
5. When they reply yes: `project.py approve --gate <gate> --quote "<their words>"`.

What counts as yes: "yes", "ok", "go ahead", "looks good", "continue". What does
not: silence, a new question, a skipped question, an answer about something else.
If they reply with a correction, apply it, show only what changed, and ask again.

The script also locks what was approved. If requirements, technologies and their
cost, server, flowcharts, or what a screen contains change afterwards, the gate closes by itself and you ask
again, showing only the difference.

## 2. Whose idea was it?

Every requirement has a `source`:

- `user`: they asked for it. Copy their words into `quote`.
- `suggested`: you think they need it. Say so when you show the list, and why.

Compare each answer with what they said earlier. If the first message says "many
doctor desks" but they ticked only "registration", do not guess: "You first
mentioned doctor desks but chose registration only. Do you want doctor desks in
the first version, later, or not at all?"

Size check before STOP 1: count the `suggested` items marked `in`. If there are more
of them than `user` items, you are designing your system, not theirs. Move some to
`later`.

Never build an item that is `later`, `out`, or not on the list, even if it is small.

## 3. Skipped answers

A skipped question is not permission to choose. Ask it once more, alone, saying
why it matters and giving your recommended answer. If they still do not answer,
set `status: assumed`, `asked_times: 2`, and show it under "We assumed".

## 4. Hard-to-undo decisions

Main database, where it runs, how customers' data is kept apart, login provider,
legal duties, or a large cost. Mark them `door: one-way`. `confirmed_by` must be:

- the id of the question where the user answered **that** topic, or
- `plan`, when the choice is shown in the plan pack they approve.

An answer about scale is not a confirmation of a database.

## 5. When a new fact arrives

Example: after the plan assumed a cloud server, the user says "we have our own
server". At once, before answering anything else about it:

1. Add to `changes`: the `fact`, their `quote`, every document it `affects`, and
   `old_terms` (words that are now wrong, such as the cloud product's name).
2. Update `server`, `cost`, `technologies`, `decisions`, `flows` in the record.
3. Update every affected document, including backup, security, network and cost
   parts, and move each into `updated`.
4. `project.py render`, then `check --gate plan`. It lists any place that still
   has the old fact.
5. Tell the user in two or three lines what changed in design, cost and risk, and
   get their yes again if the gate closed.

## 6. Coming back later

A new session or another agent runs `project.py status`, reads `project.json` and
continues. Do not ask questions that are already answered there.
