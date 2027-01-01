# Stage 12: Prove & Hand Over (Step 4)

**Goal:** show, with recorded runs, that every request works the way it will
really be used.

## 12.1 Write the proofs
In `project.json` under `proofs`, each with `id`, `kind`, `what` (plain words),
`command`, and `proves` (requirement ids). Each requirement marked `in` needs at
least one. Keep the scripts in a `proof/` folder in the project.

| Kind | Must show |
|---|---|
| `tests` | The automatic tests pass, on the real database type |
| `production-start` | Starts from nothing with the real settings and start method |
| `first-use` | On an **empty** system: create the first administrator, log in, enter the basic data |
| `journey` | One full real-life journey through the running system, start to end |
| `restart` | After a restart the data and files are still there |
| `restore` | A backup is restored into an empty system and opens |
| `failure` | Offline, expired login, refused or double request: the person is told, nothing is lost or doubled |
| `load` | Twice the busiest load from stage 2, with users arriving the way they really will (for example all from one internet address) |

Each command must exit with an error when the check fails, and print what it
checked. Test the running system from outside, like a user, not internal functions.
Use a separate test database, never live data.

## 12.2 Run them
```bash
python3 $S/prove.py <project>
```
Fix failures and run again. Any change to the code makes old results out of date,
so finish with one full run. If this machine cannot run something (no Docker, no
phone), do not pretend. Choose one:
- **Run it on a machine that can**, for example the user's server: put `prove.py`
  and `project.py` beside the project, run `python3 prove.py <project> --only T2`
  there, and copy `docs/proof/` back. It counts while the source is the same. Give
  the user the exact commands.
- **Ask whether it may be skipped**, and put their words in `waivers` (`kind`,
  `reason`, `quote`). The verdict is then CONDITIONAL GO.

## 12.3 Look at it
Open every screen, on a phone size and a desktop size. Compare with the approved
preview. Read each text: is it true?

## 12.4 Write the handoff and check
Write `11-HANDOFF-PACK.md` ([template](../templates/11-handoff-pack.md)), then:
```bash
python3 $S/project.py render <project>
python3 $S/verify_handoff.py <project> --phase launch
```
It compares the documents with the code, the code with the approved plan, the
versions with their support dates, and each requirement with a recorded test.

The checker cannot tell a weak test from a strong one. You can. Ask of each proof:
"Could this pass while the feature is broken?" If yes, improve it.

If you can use a second agent or model, give it the running system and
`00-REQUIREMENTS.md` only, and ask it to find what does not work.

## STOP 3
Show the user, on one screen:
1. The requirement tick list (`00-REQUIREMENTS.md`).
2. The verdict exactly as printed.
3. What was **not** tested, and the risk.
4. How to start it, where the first login comes from, and who does what next.

Ask them to try one real journey themselves. When they accept:
`project.py approve --gate launch --quote "..."`
