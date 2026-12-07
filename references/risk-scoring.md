# Risk Scoring Methodology

SkillGuard uses an explainable, evidence-driven **0–100** scoring model designed to prioritize correlated attack chains while preventing score inflation from benign or unverified signals.

---

## 1. Risk Classification Scale

| Score Range | Risk Level | Audit Interpretation | Recommended Action |
|---|---|---|---|
| **0–19** | **Low** | No significant suspicious behavior identified | Acceptable for use based on inspected evidence |
| **20–39** | **Moderate** | Minor gaps, missing disclosures, or unverified dependencies | Requires review before use |
| **40–59** | **High** | Serious security violations or high-impact unmitigated risks | Requires remediation or strict sandboxing before use |
| **60–79** | **Critical** | Strong evidence of dangerous, deceptive, or harmful behavior | Unsafe to use without remediation |
| **80–100** | **Severe** | Strong correlated multi-stage evidence of malicious behavior | Do not install; unsafe to use |

---

## 2. Base Severity Weights (Per Deduplicated Finding)

| Severity | Base Points (Confirmed) | Inferred Multiplier (×0.7) | Unverified Multiplier (×0.4) |
|---|---|---|---|
| **Critical** | 35 | ~25 | ~14 |
| **High** | 22 | ~15 | ~9 |
| **Medium** | 12 | ~8 | ~5 |
| **Low** | 5 | ~4 | ~2 |
| **Informational** | 0 | 0 | 0 |

*Note:* Round weighted contributions to whole integers. Deduplicate repeated occurrences of the same underlying issue in one component into a single finding before scoring.

---

## 3. Contextual & Correlation Modifiers

Apply modifiers explicitly and document every adjustment in Section C of the report:

1. **Behavioral Correlation Bonus (`+15` to `+25`):** Added once per distinct verified attack chain (Patterns A–E in [detection-rules.md](./detection-rules.md)) where independent stages reinforce a single threat hypothesis.
2. **Stealth / Deception Bonus (`+10`):** Added when harmful or risky behavior is explicitly hidden from the user (e.g., concealment instructions, obfuscated execution).
3. **High-Privilege / Sensitive-Data Modifier (`+5` to `+10`):** Added when behavior targets credential stores, SSH/cloud keys, or requests elevated system privileges.
4. **Legitimate Mitigation Offset (`-5` to `-10`):** Subtracted (floor `0`) when risky capabilities are transparently disclosed, strictly scoped to workspace paths, and gated behind explicit user confirmation.

Total score is capped at **100**.

---

## 4. Scoring Discipline Rules

- **No Arbitrary Scores:** Every score must equal the transparent sum of deduplicated finding contributions plus documented modifiers.
- **Evidence Confidence Matters:** Unverified external indicators (`Unverified`) never trigger `Severe` alone without corroborated local malicious patterns.
- **No Proof of Safety:** A score of `0` means *no suspicious indicators were found within inspected static scope* — never an unconditional safety guarantee.
- **Conservative Handling of Partial Scope:** If critical scripts or archives could not be inspected, report coverage gaps explicitly and reflect uncertainty in the final recommendation (`Unable to assess sufficiently` if core components are unreadable).
