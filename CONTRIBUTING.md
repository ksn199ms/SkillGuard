# Contributing to SkillGuard

Contributions that improve detection precision, reduce false positives, or clarify platform compatibility are welcome.

---

## Contribution Principles
1. **Pure Agent Skill Architecture:** Keep SkillGuard dependency-free (no mandatory Rust, Node.js, Python runtime, backend server, or paid API requirements).
2. **Modularity:** Keep `SKILL.md` concise and focused on execution flow; place deep criteria in `references/` and module specifics in `rules/`.
3. **Safety First:** Never commit real malware, active exploit code, or live credentials to documentation or tests.

## Adding or Updating Detection Rules
Each rule file under `rules/` must include:
- **Scope:** Clear boundary of what the module detects and 1–2 parent security categories.
- **High-Signal Static Indicators:** Concrete, explainable static patterns.
- **Behavioral Correlation Triggers:** How findings escalate when paired with other stages.
- **False-Positive Exclusions:** Explicit guidance separating benign developer patterns from real risks.
- **Severity & Confidence Guidance:** Consistent mapping to SkillGuard's `risk-scoring.md` model.

## Testing Requirements
Every rule change must include or update synthetic fixtures in `tests/`:
- Add benign control samples verifying no false positives.
- Add harmless synthetic suspicious/malicious fixtures demonstrating expected detection.
- Update corresponding expectations in `tests/expected-findings/` and document test results in `CHANGELOG.md`.

## Documentation Standards
- Use clear, neutral, evidence-oriented language.
- Verify all relative Markdown file links resolve cleanly.
- Maintain compliance with the Agent Skills `SKILL.md` frontmatter limits (`name` ≤ 64 chars, `description` ≤ 1024 chars).
