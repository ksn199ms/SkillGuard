# Changelog

All notable changes to SkillGuard are documented in this file.

## [1.0.0] - 2026-12-07

### Added
- Core `SKILL.md` security auditing engine conforming to the open Agent Skills specification.
- Twelve detection modules covering prompt injection, credential theft, data exfiltration, dangerous commands, suspicious network activity, obfuscation, dependency risks, filesystem access, persistence, MCP/tool permissions, installation risk, and behavioral correlation.
- Eight structured references: `threat-model.md`, `detection-rules.md`, `risk-scoring.md`, `security-checklist.md`, `platform-compatibility.md`, `false-positive-guidelines.md`, `audit-workflow.md`, and `reporting-standard.md`.
- Three standardized report templates: `security-report.md`, `executive-summary.md`, and `remediation-report.md`.
- Version comparison workflow (`vA` vs. `vB`) for auditing newly introduced risks across skill updates.
- Synthetic non-functional test suite covering 8 benign, 6 suspicious, and 8 malicious simulation scenarios with expected finding criteria.
- Enterprise project documentation (`README.md`, `SECURITY.md`, `CONTRIBUTING.md`, `LICENSE`).
