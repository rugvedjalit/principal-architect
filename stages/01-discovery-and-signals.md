# Stage 1: Requirements (Step 1, Understand)

**Goal:** a short list, in the user's words, of what will and will not be built,
agreed by them. No technology names yet.

**Load:** [../references/signals.md](../references/signals.md). Existing code:
also [../modes/brownfield.md](../modes/brownfield.md). AI features: also
[../modes/ai-llm.md](../modes/ai-llm.md).

**Industry:** read the one file in `../industries/` that fits: `healthcare`,
`education`, `online-shop`, `restaurant-hotel`, `real-estate` (also maps and land),
`finance`, `hr-payroll`, `factory-stock`, `government-ngo`, `company-website`, or
`other` (a method for every other field). Two only when the project is really a mix.
Save the name in `project.industry`. Its lists are hints, not orders: take what this
user needs.

## 1.1 Start the record
- `project.py status`. If there is no record, `project.py init`.
- Look in the folder for existing code or documents before asking anything.

## 1.2 Write down what they already said
From their first message, before any question:
- Each request becomes a requirement: `source: user`, `quote`: their words.
- Each answer already given fills a question (`status: answered`). Do not ask again.

## 1.3 Find what they did not say
Go through every section of `signals.md` silently. For each match, add a
requirement with `source: suggested` and a one-line reason. Keep those they would
be hurt without (backup, login, privacy); put nice extras in `later`. Do the same
with "Must never go wrong" and "Rules" in the industry file.

Also think through one real day of the system, from opening to closing, for every
type of user. What happens when the internet, power, a person or a device fails?
When something was typed wrong, who corrects or removes it?

**Start from the smallest version that is useful on day one.** List the few things
the people on the spot must do, and nothing else, as `in`. A big system nobody
asked for is a failure, not a bonus. For each suggestion ask: "If this is missing
on the first day, does someone get hurt, lose data or have to stop work?" If no,
it is `later`.

## 1.4 Ask
First find out how it works today and who decides:
- "How is this done now: paper, Excel, phone? Which paper form do you fill in?"
  (Ask for a photo of it. It usually shows the real fields.)
- "Who will use it every day, and have you asked them what they need?" If not,
  offer a short list of questions the user can take to that person.
- "Which photos, papers, maps or files go in and come out?" (Ask for one sample of each.)
- "What will **not** be there: no printer, no TV, no scanner, no internet?"

At most 7 questions in all, each with your recommended answer (see
[../protocol/plain-language.md](../protocol/plain-language.md)). These six topics
must end up answered, because each changes what is built:

| Topic (`decides`) | Find out |
|---|---|
| `scope` | Which features now, later, never. Plan only, or plan and build? |
| `scale` | How many people, when it is busiest, how long it runs (for an event: days, hours, desks, minutes per person) |
| `hosting` | **Do they already have a server, always-on computer or cloud account?** Its size? Is the internet there reliable? |
| `budget` | Money once and per month; zero is fine |
| `operations` | Who installs, runs and repairs it, and what they are comfortable with |
| `data` | What private details about people, which country, how long they are kept (not file formats) |

Take the one or two most important questions from the industry file into the seven.
Ask about money handling, integrations, languages or devices only if they matter here.

In the same message, show the draft list (in, later, not included) so they can
correct it while answering.

**Before you end your turn, save exactly what you asked**: number the questions the
same way in the record, with the full wording in `ask`, the answer choices in
`options` (`{"a": "...", "b": "..."}`), one or two topics per question, your pick in `recommended`, and
`asked_times`. Another agent may receive the reply "2b" and must know what it means.
`project.py check --gate scope --ready` lists questions saved without wording.

**End your turn.**

## 1.5 After they answer
- Save each answer in full words, not "b". For a skipped question follow "Skipped answers" in
  [../protocol/gates-and-changes.md](../protocol/gates-and-changes.md).
- Compare answers with their first message and with each other. Show any conflict.
- **The newest words win.** If they now say "only X" or "just X", move everything
  else they did not name out of `in`, including your earlier suggestions and parts
  of their first message. Tell them what you removed in one line. Keep only what
  protects people or data (login, backup) and mark it as your suggestion.
- For an event or a place with desks, run `capacity_estimator.py --visitors ...
  --station ...` now. If the desks cannot serve that many people, say so now: it
  matters more than any software choice.
- `project.py check --gate scope --ready`

## STOP 1
Show the final list and ask "Is this right? Shall I make the plan?" Then **end
your turn** and wait.

Only exception: they said yes to the list ("the list is right, make the plan") and
since then you only applied what they told you to. If you added an item, an
assumption or a warning they have not seen, show it and stop.

Then: `project.py approve --gate scope --quote "..."`

For Tier 2 and 3, write `01-DISCOVERY-BRIEF.md` in step 3 from the record
([template](../templates/01-discovery-brief.md)).
