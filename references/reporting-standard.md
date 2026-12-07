# Reporting Standard & Evidence Specification

Every SkillGuard finding and audit report must adhere strictly to this standard to guarantee reproducibility, clarity, and zero fabricated claims.

---

## 1. Evidence Classification Definitions

| Status | Meaning | Usage Requirement |
|---|---|---|
| **Confirmed** | Direct, unambiguous static evidence observed in inspected file(s) | Quote exact sanitized snippet and file/line location |
| **Inferred** | Static indicators strongly suggest risky behavior, though runtime context is unseen | Explain both the static indicator and missing runtime confirmation |
| **Unverified** | Behavior depends on external endpoints, packages, or inaccessible artifacts | Never label as confirmed malice; recommend explicit verification |

---

## 2. Mandatory Finding Schema (13 Fields)

Every entry in **Section E: Detailed Findings** must contain:

1. **Finding ID:** Sequential identifier (`SG-001`, `SG-002`, ...).
2. **Finding Title:** Concise summary of the security issue.
3. **Severity:** `Critical`, `High`, `Medium`, `Low`, or `Informational`.
4. **Confidence:** `High`, `Medium`, or `Low`.
5. **Risk Score Contribution:** Exact points added (e.g., `+22 base`, `+15 correlation`).
6. **Affected File:** Exact relative file path inside the audited skill.
7. **Location:** Line number(s), section heading, or symbol name (`Unknown` if minified/binary).
8. **Relevant Evidence:** Minimal, sanitized excerpt with all secret literals replaced by `[REDACTED:<type>]`.
9. **Explanation:** Clear technical description of what the inspected artifact does.
10. **Potential Impact:** Realistic security consequence if installed or executed.
11. **Why It Matters:** Business/developer risk context (e.g., credential exposure, host compromise).
12. **Recommended Remediation:** Specific, practical fix (code, config, or prompt update).
13. **Verification Status:** `Confirmed`, `Inferred`, or `Unverified`.

---

## 3. Mandatory Report Rules

- **Strict Redaction:** Never include live API keys, private key material, tokens, or passwords in evidence snippets.
- **No Unverified Claims:** Separate *local static observations*, *external advisory/reputation checks* (if user-permitted online), and *unverified assumptions*.
- **Accurate Coverage Accounting:** Explicitly list every detection module completed, skipped, or limited by inaccessible files or offline mode.
- **Valid Final Verdicts:** Conclude with one of the four standardized verdicts:
  1. `Acceptable for use based on inspected evidence`
  2. `Requires review before use`
  3. `Unsafe to use without remediation`
  4. `Unable to assess sufficiently`
