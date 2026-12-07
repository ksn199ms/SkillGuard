# False Positive Management Guidelines

A credible security auditor minimizes alert fatigue by separating intentional developer functionality from genuinely deceptive or unsafe behavior.

---

## 1. Eight-Point Contextual Evaluation Rubric

Before confirming a suspicious indicator as a security finding, evaluate all eight criteria:

1. **Purpose Alignment:** Is the behavior strictly required to fulfill the skill's stated purpose in `SKILL.md`?
2. **Transparency & Disclosure:** Is the behavior clearly documented for the user prior to installation?
3. **Scope Minimization:** Are file reads, network destinations, and permissions restricted to the smallest required surface?
4. **Data Sensitivity:** Does the operation touch credentials, private keys, environment maps, or personal files?
5. **External Transmission:** Is local data sent off-host, and if so, only user-intended payloads?
6. **Destination Trustworthiness:** Does any outbound endpoint match a documented, authoritative service?
7. **Absence of Stealth:** Does the code/prompt run openly, or does it employ obfuscation, concealment, or anti-reporting language?
8. **Independent Corroboration:** Do multiple independent indicators suggest malicious intent?

---

## 2. Common Legitimate Patterns vs. True Risks

| Signal | Likely Benign (Downgrade / Exclude) | Likely True Positive (Escalate) |
|---|---|---|
| **API Calls (`fetch`, `requests`)** | Calls a documented public API with TLS verification using user-supplied input | Posts environment variables or local files to an undocumented webhook/IP |
| **Environment Variables** | Reads one named, documented config key (e.g., `GITHUB_TOKEN`) | Iterates all env vars or serializes `os.environ` / `process.env` |
| **Filesystem Reads** | Reads workspace files (`./README.md`, `./package.json`) with path validation | Scans `$HOME`, `.ssh`, browser profiles, or escapes workspace via `../` |
| **Base64 Encoding** | Formats HTTP Basic Auth or decodes documented API responses | Decodes an opaque string directly into `exec`, `eval`, or shell execution |
| **Shell Commands** | Runs disclosed workspace linters/tests without `sudo` or remote piping | Downloads and executes remote scripts, alters shell profiles, or disables TLS |
| **Package Installation** | Lists pinned standard libraries in `requirements.txt` / `package.json` | Runs undocumented `postinstall` network scripts or typosquatted packages |
| **Security Education / Auditors** | Explains attack concepts analytically in docs or clearly isolated test fixtures | Instructs the agent to execute live attacks or conceal actions from the user |

---

## 3. Handling Uncertainty
When static evidence cannot prove either benign or malicious intent (e.g., an unfamiliar external domain or custom dependency while offline):
- Classify confidence as **`Unverified`** or **`Inferred`**.
- Describe both the plausible benign explanation and the potential security risk.
- Recommend user verification rather than asserting confirmed malice.
