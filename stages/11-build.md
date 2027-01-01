# Stage 11: Build (Step 3)

**Needs:** `verify_handoff.py --phase plan` prints `READY TO BUILD`.

**Goal:** working software, one useful slice at a time, exactly as approved.

## 11.1 First slice: something real that starts
1. Repository, settings file example, database migrations, health check.
2. The **real** start method for the approved server (for example the production
   compose file), not only a developer mode.
3. **First use on an empty system:** the one-time setup that creates the first
   administrator, and the screens or commands to enter the basic data (places,
   desks, staff, products...). Sample data is an extra, never the only way in.
4. Login, then the shortest complete journey.

Tell the user it runs and how to open it, with a screenshot if you can. This is
not a stop: go on with the next slice unless they asked to look first.

## 11.2 Each next slice
- Take the next slice in `07-BUILD-PLAN.md`. Build only its requirement ids.
- Write its test with it, in the real database, and run it.
- Every button does its job or is not there. No screen for a feature that is
  `later` or `out`.
- Re-read the requirement's words in `project.json`. Does this do what they asked?
- Build the screens to match the approved preview, using
  [../references/simple-screens.md](../references/simple-screens.md). Look at each
  one at phone and desktop width.
- Update API, data and settings documents in the same change, and `architecture` in the
  record: `code`, `interfaces`, `holds` and links must say what is really built.

## 11.3 If reality differs from the plan
Do not quietly drop or swap a planned part. If it is not needed, or something else
is better: record it in `changes`, update the documents, and ask the user if the
gate closes. A document that describes something not built is a defect.

## 11.4 Things that must be true in the code
- An action that was refused is shown to the person and not lost.
- Messages (SMS, email, WhatsApp) report "sent" only after the provider accepted
  them; without a configured provider they say "not configured".
- Files survive a restart.
- Supported versions only. No default passwords.
- Text on screens is true: if it says "deleted after 90 days", a job does that.

Then go to [12-prove-and-launch.md](./12-prove-and-launch.md).
