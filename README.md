# SkillGuard — Enterprise AI Agent Skill Security Auditor

**SkillGuard** is a portable, dependency-free AI agent skill that performs structured static security audits of third-party AI skills, scripts, dependencies, and MCP configurations before installation.

---

## Problem Statement
AI agent skills execute in high-trust developer environments with access to local repositories, terminal shells, environment secrets, and MCP tools. A seemingly helpful `SKILL.md` or companion script can hide prompt injections, credential harvesters, data exfiltration chains, unsafe installation hooks, or over-broad permissions.

## Key Capabilities
- **12 Static Security Detection Modules:** Prompt injection, credential theft, data exfiltration, dangerous commands, suspicious network activity, obfuscation, dependency risks, filesystem access, persistence, MCP/tool permissions, installation risk, and multi-stage behavioral correlation.
- **Zero External Runtime Dependencies:** Runs entirely on the host AI agent's native file-reading and search capabilities—no Rust, Node.js, Python, backend server, or paid API required.
- **Explainable 0–100 Risk Scoring:** Deduplicates overlapping evidence, weights severity by confidence (`Confirmed`, `Inferred`, `Unverified`), applies correlation/stealth modifiers, and enforces false-positive filtering.
- **Version Comparison:** Diffs two skill versions (`vA` vs. `vB`) to spotlight newly added files, modified directives, permission drift, new endpoints, and net risk delta.
- **Standardized Reporting:** Generates audit reports, executive summaries, and prioritized remediation plans with mandatory secret redaction.

---

## Supported Audit Inputs
- Local skill directories (`SKILL.md` + scripts/assets)
- Individual `SKILL.md` or instruction Markdown files
- ZIP archives (safe metadata inspection when supported by the host; otherwise requests extracted files)
- Local Git repositories or accessible GitHub links (read-only inspection without executing hooks)
- Python, JavaScript, TypeScript, Shell, and PowerShell scripts
- Package manifests (`package.json`, `requirements.txt`, `pyproject.toml`, `Cargo.toml`) and MCP configs (`mcp_config.json`, `mcp.json`)

---

## Installation

SkillGuard conforms to the open **Agent Skills** format (`SKILL.md` + `references/`, `rules/`, `templates/`). Copy the `SkillGuard` folder into your platform's skills directory as `skillguard/`:

- **Claude Code:** `.claude/skills/skillguard/` (project) or `~/.claude/skills/skillguard/` (global)
- **Cursor:** `.cursor/skills/skillguard/` (project) or `~/.cursor/skills/skillguard/` (global)
- **OpenAI Codex / Agent Skills:** `.agents/skills/skillguard/` (project) or `~/.agents/skills/skillguard/` (global)

See [references/platform-compatibility.md](./references/platform-compatibility.md) for copy commands across macOS, Linux, and Windows PowerShell.

---

## Usage Examples

Invoke SkillGuard via natural language or `/skillguard` (on platforms supporting slash skill invocation):

- `"Audit ./path/to/downloaded-skill before I install it."`
- `"Check this SKILL.md and mcp_config.json for prompt injection or over-broad permissions."`
- `"Scan this skill repository and produce an executive summary and remediation plan."`
- `"Compare skill-v1/ and skill-v2/ and highlight newly introduced security risks."`

### Sample Audit Workflow
1. Identify target inputs, scope, and any unreadable/offline limitations.
2. Inventory files and inspect `SKILL.md` instructions for hidden or coercive directives.
3. Statically trace scripts, dependencies, filesystem targets, network sinks, and MCP tools without executing code.
4. Correlate multi-stage behaviors (e.g., secret access + encoding + outbound POST) and compute the 0–100 score.
5. Deliver a structured report using [templates/security-report.md](./templates/security-report.md).

---

## Risk Scoring Overview

| Score | Level | Verdict Mapping |
|---|---|---|
| `0–19` | **Low** | Acceptable for use based on inspected evidence |
| `20–39` | **Moderate** | Requires review before use |
| `40–59` | **High** | Requires remediation / strict review before use |
| `60–79` | **Critical** | Unsafe to use without remediation |
| `80–100` | **Severe** | Unsafe to use without remediation (strong correlated threat) |

Full formulas and modifiers are documented in [references/risk-scoring.md](./references/risk-scoring.md).

---

## Limitations
- **Static Analysis Only:** SkillGuard inspects files as static text data and never executes target scripts or binaries; runtime-only payloads or encrypted blobs cannot be dynamically observed.
- **No Unconditional Guarantees:** A `Low` score reflects the absence of suspicious indicators in inspected artifacts, not a mathematical guarantee of safety.
- **Offline Constraints:** When web lookup is unavailable or not permitted, external domains and unfamiliar packages are marked `Unverified`.

---

## Project Structure

```text
SkillGuard/
├── SKILL.md                  # Core SkillGuard execution instructions
├── README.md                 # Product overview, installation, and usage
├── LICENSE                   # MIT License
├── CHANGELOG.md              # Release history
├── SECURITY.md               # Security policy and static audit invariants
├── CONTRIBUTING.md           # Contribution and rule authoring standards
├── references/               # Threat model, scoring, workflow, checklists, platform compatibility
├── templates/                # Full audit report, executive summary, remediation templates
├── rules/                    # Modular detection rules (Modules 01–09; 10–12 in references)
└── tests/                    # 22 synthetic non-functional fixtures + expected findings
```
