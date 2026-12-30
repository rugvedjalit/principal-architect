# Contributing to `deployment-ready-system`

Thank you for helping keep this Principal-grade skill sharp, honest, and up to date!

## Ways to Contribute
1. **Refresh the Local Tech KB (`kb/*.md`):** Update changed OSS licenses, EOL statuses, or new standout tools, and bump the `Verified: YYYY-MM-DD` date at the top of the updated file.
2. **Improve Signal Detection & Guardrails:** Add real-world production failure modes to `references/signals.md` or `protocol/prr-gate.md`.
3. **Add Golden Benchmark Cases:** Extend `tests/golden_cases.md` with new anti-overengineering test scenarios.
4. **Enhance Zero-Dep CLIs:** Keep `scripts/*.py` strictly Python 3 standard-library only (zero `pip` dependencies).

## Design Rules for Pull Requests
- **Stay Agent-Agnostic:** Never hardcode vendor-specific tool names or syntax in `SKILL.md`, `stages/`, or `protocol/`.
- **Respect Context Budgets:** Keep `SKILL.md` ≤ 180 lines and each stage playbook ≤ 220 lines.
- **Run Self-Tests Before Opening a PR:**
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **License & Attribution:** All contributions are submitted under Apache-2.0 (Section 5 of `LICENSE`). Retain `LICENSE` and `NOTICE` attributing original author **Rugved Jalit**.
