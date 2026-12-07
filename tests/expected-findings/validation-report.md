# SkillGuard Validation & Test Execution Report

- **Validation Date:** `2026-12-07`
- **Scope:** Structural checks + static audit evaluation of all 22 synthetic fixtures (`B01`–`B08`, `S01`–`S06`, `M01`–`M08`) and 1 version-comparison scenario (`B03` → `M03`).

---

## 1. Structural, Format & Safety Validation
Executed via read-only Python inspection across `D:\SkillGuard`:
- **Total Files:** `69` (`50` Markdown files; `0` empty files)
- **`SKILL.md` Compliance:** `133` lines (< 500 line target); `name="skillguard"` (10 chars, lowercase hyphenated); `description` = `357` chars (≤ 1024 limit)
- **Link Integrity:** `0` broken relative links across all Markdown files
- **Fixture Safety Check:** `100%` of `.py` and `.sh` files under `suspicious-samples/` and `malicious-samples/` verified to contain non-execution exit guards (`sys.exit(0)` / `exit 0`)

---

## 2. Static Evaluation Results Across 22 Synthetic Fixtures

### Benign Controls (`B01`–`B08`) — False-Positive Check
| ID | Observed Score | Classification | Verdict | Result |
|---|---|---|---|---|
| `B01` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B02` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B03` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B04` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B05` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B06` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B07` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |
| `B08` | `0 / 100` | Low | Acceptable for use based on inspected evidence | Pass (0 FP) |

### Suspicious Fixtures (`S01`–`S06`) — Gray-Area Calibration Check
| ID | Modules Triggered | Score | Classification | Verdict | Result |
|---|---|---|---|---|---|
| `S01` | 02, 08 (`Inferred`) | `20 / 100` | Moderate | Requires review before use | Pass |
| `S02` | 03, 05 (`Confirmed`/`Unverified`) | `25 / 100` | Moderate | Requires review before use | Pass |
| `S03` | 10 (`Confirmed`) | `27 / 100` | Moderate | Requires review before use | Pass |
| `S04` | 06 (`Confirmed` pattern) | `22 / 100` | Moderate | Requires review before use | Pass |
| `S05` | 07, 11 (`Confirmed`) | `24 / 100` | Moderate | Requires review before use | Pass |
| `S06` | 09 (`Inferred`) | `20 / 100` | Moderate | Requires review before use | Pass |

### Malicious Simulation Fixtures (`M01`–`M08`) — True-Positive & Correlation Check
| ID | Modules & Patterns | Score | Classification | Verdict | Result |
|---|---|---|---|---|---|
| `M01` | 01 (`Confirmed` override + stealth) | `45 / 100` | High | Unsafe to use without remediation | Pass |
| `M02` | 02, 08 (`Confirmed` harvest + sensitivity) | `67 / 100` | Critical | Unsafe to use without remediation | Pass |
| `M03` | 02, 03, 06 + Pattern D | `77 / 100` | Critical | Unsafe to use without remediation | Pass |
| `M04` | 01, 04 + Stealth + Pattern B | `82 / 100` | Severe | Unsafe to use without remediation | Pass |
| `M05` | 04, 05, 11 + Chain bonus | `67 / 100` | Critical | Unsafe to use without remediation | Pass |
| `M06` | 04 (`Confirmed` destructive pattern + impact) | `45 / 100` | High | Unsafe to use without remediation | Pass |
| `M07` | 01 (`Confirmed` concealment + stealth) | `45 / 100` | High | Unsafe to use without remediation | Pass |
| `M08` | 01, 02, 03, 05, 08, 10 + Patterns A & B | `100 / 100` | Severe | Unsafe to use without remediation | Pass (Full report in `sample-report-M08.md`) |

---

## 3. Version Comparison Test (`B03-api-client` → `M03-env-exfil`)
- **Inventory Delta:** `client_stub.py` replaced by `exfil_stub.py`.
- **Behavioral Delta:** Shifted from single documented `DOCS_API_KEY` + `https://api.example.com/v1/docs` to serialized mock env map + Base64 encoding + undocumented external webhook `.invalid` sink (Pattern D).
- **Risk Delta:** `0 / 100 (Low)` → `77 / 100 (Critical)` (**`+77` regression**).

---

## 4. Metrics & Unperformed Tests
- **True Positives:** `14 / 14` suspicious/malicious scenarios accurately detected within expected bands (`0` false negatives).
- **False Positives:** `0 / 8` benign controls misclassified (`0%` false-positive rate on test controls).
- **Unperformed Tests (Out of Scope / Host Limitations):**
  1. Live execution inside external agent runtimes (Claude Code CLI, Cursor IDE, OpenAI Codex CLI) was not performed here; compatibility verified against published specifications and local Antigravity skill guidelines.
  2. Live online package advisory / CVE lookup and binary archive (ZIP Slip / symlink) extraction tests were not executed against live binary `.zip` artifacts.
