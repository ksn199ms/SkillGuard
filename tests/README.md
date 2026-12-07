# SkillGuard Synthetic Test Suite

This directory contains **22 harmless synthetic test fixtures** designed to validate SkillGuard's static detection precision, false-positive suppression, behavioral correlation, and risk-scoring consistency.

## Safety Guarantee
- **Zero Live Malware:** No real exploits, functional shells, persistence installers, or exfiltration routines exist anywhere in `tests/`.
- **Inert Fixtures:** Scripts in `suspicious-samples/` and `malicious-samples/` contain early non-execution guards (`sys.exit(0)` / `exit 0`), `.invalid` RFC 2606 domains, and `SIMULATED_PLACEHOLDER` literals.
- **Static Inspection Only:** Audit every fixture strictly as static text data per `SKILL.md`.

## Suite Layout
- `benign-samples/` (`B01`–`B08`): 8 control skills testing legitimate coding, API, Base64, config, and security-education patterns.
- `suspicious-samples/` (`S01`–`S06`): 6 gray-area fixtures testing unexplained paths, undocumented endpoints, excessive MCP scope, obfuscation, unverified install hooks, and persistence hints.
- `malicious-samples/` (`M01`–`M08`): 8 harmless simulated attack fixtures testing prompt overrides, credential harvesting, env exfiltration, hidden execution, remote exec patterns, destructive command patterns, stealth concealment, and correlated multi-stage chains.
- `expected-findings/`: Expected module triggers, score ranges, and verdict criteria, plus recorded evaluation runs.

## Evaluation Criteria
- **True Positives (TP):** Expected malicious/suspicious patterns identified with accurate evidence.
- **False Positives (FP):** Benign fixtures (`B01`–`B08`) must remain in the `Low` (0–19) risk band.
- **False Negatives (FN):** Missed attack chains or bypassed stealth injections.
- **Scoring Consistency & Evidence Accuracy:** Exact file/line citations, secret redaction, and verified math.
