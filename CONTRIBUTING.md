# Contributing to `principal-architect`

Thank you for helping keep this Principal-grade skill sharp, honest, and up to date!

## Ways to Contribute
1. **Refresh the local knowledge base:** edit the tables in `kb/*.md` and add the
   official site, repository and pricing page to `kb/sources.json`. Add a price only
   if you read it on the official page, with the date in `price_checked_on`. Then run
   `GITHUB_TOKEN=... python3 scripts/refresh_kb.py`, which fetches licences, versions
   and support dates into `kb/facts.json`. Never edit `facts.json` by hand.
2. **Improve Signal Detection & Guardrails:** Add real-world production failure modes to `references/signals.md` or `protocol/prr-gate.md`.
3. **Add or correct an industry file** in `industries/`: at most 75 lines, same headings, every
   rule with its official link and ✔ (you read the official page) or ○ (you did not), and
   a new date in "Checked".
4. **Run trial cases:** follow `tests/golden_cases.md` with a real agent, and report what it did wrong. Every failure becomes a check or a test.
5. **Enhance Zero-Dep CLIs:** Keep `scripts/*.py` strictly Python 3 standard-library only (zero `pip` dependencies).

## Design Rules for Pull Requests
- **Stay Agent-Agnostic:** Never hardcode vendor-specific tool names or syntax in `SKILL.md`, `stages/`, or `protocol/`.
- **Respect Context Budgets:** Keep `SKILL.md` ≤ 180 lines and each stage playbook ≤ 220 lines.
- **Run Self-Tests Before Opening a PR:**
  ```bash
  python3 -m unittest discover -s tests
  python3 scripts/refresh_kb.py --check
  ```
- **License & Attribution:** All contributions are submitted under Apache-2.0 (Section 5 of `LICENSE`). Retain `LICENSE` and `NOTICE` attributing original author **Rugved Jalit**.
