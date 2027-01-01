# Stage 10: Design Review (end of planning)

**Goal:** attack your own design before anyone builds it.

**Load:** [../protocol/prr-gate.md](../protocol/prr-gate.md).

## 10.1 Review
Go through the 8 review points using the risks from stage 9. Give each finding
`P0`, `P1` or `P2`, a named owner and a fix. **Fix every P0 now**, in the affected
documents.

Ask in particular:
- Is there any part that no approved requirement or number needs? Remove it.
- Could the person who will run this fix it alone at night?
- Does it work where it will really be used: shared internet, power cuts, old
  phones, people who cannot read English?
- Does every document agree with `project.json` and with each other?

## 10.2 Check
```bash
python3 $S/project.py render <project>
python3 $S/verify_handoff.py <project> --phase plan
```
Fix everything until it prints `READY TO BUILD`. If a fix changes what the user
approved, the gate closes: show the difference and ask.

## 10.3 Go on
- `plan-only`: tell the user the design is ready, what was not tested because
  nothing is built, and the first three build tasks. Done.
- `plan-and-build`: go to [11-build.md](./11-build.md).
