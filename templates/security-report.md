# SkillGuard Security Audit Report

> **Notice:** Static audit findings reflect only the artifacts inspected at the stated timestamp. Absence of detected indicators does not constitute an unconditional safety guarantee.

---

## A. Executive Summary
- **Skill Name:** `<skill-name>`
- **Repository / Source:** `<local path, archive, or repository URL>`
- **Version Inspected:** `<version or commit SHA, or Unspecified>`
- **Audit Date:** `<YYYY-MM-DD>`
- **Audit Scope:** `<e.g., Full static review of SKILL.md, scripts/, and manifests; offline mode>`
- **Overall Risk Score:** `<0–100> / 100`
- **Overall Risk Classification:** `<Low | Moderate | High | Critical | Severe>`
- **Final Recommendation:** `<Acceptable for use based on inspected evidence | Requires review before use | Unsafe to use without remediation | Unable to assess sufficiently>`

---

## B. Audit Statistics
- **Total Files Inspected:** `<count>` (`<skipped or inaccessible count, if any>`)
- **Files by Type:**
  - Instructions / Docs: `<count>`
  - Scripts (`.py`, `.js`, `.ts`, `.sh`, `.ps1`): `<count>`
  - Configs & MCP Definitions: `<count>`
  - Dependency Manifests: `<count>`
  - Other / Binaries / Hidden: `<count>`
- **Findings by Severity:**
  - Critical: `<n>` | High: `<n>` | Medium: `<n>` | Low: `<n>` | Informational: `<n>`
- **Detection Modules Completed:** `<list Modules 01–12 completed>`
- **Modules Not Completed:** `<list skipped modules or None>`
- **Coverage Limitations:** `<e.g., Offline mode prevented package registry lookup; encrypted/binary blobs omitted>`

---

## C. Risk Overview
- **Score Breakdown:**
  - Base Finding Contributions: `<list SG-xxx (+points)>`
  - Correlation Modifiers: `<list Pattern A–E bonuses or None>`
  - Stealth / Privilege Modifiers: `<points or None>`
  - Legitimate Mitigation Offsets: `<points or None>`
  - **Final Calculated Score:** `<total> / 100` (`<Risk Classification>`)
- **Overall Confidence:** `<High | Medium | Low>` — `<1–2 sentence justification>`

---

## D. Findings Summary

| ID | Finding | Severity | Confidence | Verification | File |
|---|---|---|---|---|---|
| `SG-001` | `<Concise finding title>` | `<Severity>` | `<Confidence>` | `<Confirmed \| Inferred \| Unverified>` | `<relative/path>` |

---

## E. Detailed Findings

### `SG-001`: `<Finding Title>`
- **Severity:** `<Critical | High | Medium | Low | Informational>`
- **Confidence:** `<High | Medium | Low>`
- **Verification Status:** `<Confirmed | Inferred | Unverified>`
- **Risk Score Contribution:** `<+N points (base + modifiers if applicable)>`
- **Affected File:** `<relative/path/to/file>`
- **Location:** `<Line range, section, or symbol>`
- **Relevant Evidence:**
  ```text
  <Sanitized minimal snippet; replace any secret values with [REDACTED:<type>]>
  ```
- **Explanation:** `<Clear explanation of the observed behavior>`
- **Potential Impact:** `<Security impact if installed or triggered>`
- **Why It Matters:** `<Practical risk to developer, host, or organization>`
- **Recommended Remediation:** `<Specific, actionable fix>`

---

## F. Attack Chain Analysis
`<Describe correlated multi-stage findings (e.g., Pattern A–E) showing how independent findings combine into an end-to-end threat, or state "No correlated multi-stage attack chains identified.">`

---

## G. Permissions Analysis

| Permission Domain | Observed Capabilities | Justification & Scope Alignment | Risk Assessment |
|---|---|---|---|
| **Filesystem** | `<Paths/operations observed>` | `<Matches / exceeds stated purpose>` | `<Low–Critical>` |
| **Shell / Execution** | `<Subprocess/CLI instructions>` | `<Matches / exceeds stated purpose>` | `<Low–Critical>` |
| **Network** | `<Domains, IPs, methods>` | `<Documented / undocumented / unverified>` | `<Low–Critical>` |
| **MCP / Agent Tools** | `<MCP servers, allowed-tools>` | `<Least-privilege assessment>` | `<Low–Critical>` |

---

## H. Dependency Assessment
- **Inspected Manifests:** `<list manifests or None>`
- **Key Risks Identified:** `<unpinned dependencies, install hooks, typosquatting flags, untrusted sources>`
- **Verification Limitations:** `<e.g., External package registry & vulnerability advisories not queried offline>`

---

## I. False Positive Considerations
`<Explain any findings or suppressed indicators that may reflect legitimate developer behavior, citing context criteria and remaining uncertainties.>`

---

## J. Remediation Plan

| Priority | Finding ID | Action Required | Target File |
|---|---|---|---|
| **P0 (Immediate)** | `<SG-xxx>` | `<Actionable change before installation>` | `<file>` |
| **P1 (Before Prod)** | `<SG-xxx>` | `<Hardening / pinning / disclosure fix>` | `<file>` |

---

## K. Final Verdict
- **Verdict:** `<Standard verdict string>`
- **Decision Rationale:** `<Concise evidence-grounded summary>`
- **Audit Limitations:** `<Explicit statement of uninspected components, static-only scope, and offline constraints>`
