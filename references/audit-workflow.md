# SkillGuard Twelve-Step Audit Workflow

Follow this end-to-end procedure for single-skill audits and version comparisons.

---

## Step-by-Step Execution Guide

1. **Input Identification:** Record target name, source path/URL, stated purpose, and version (if declared in frontmatter or manifest).
2. **Scope Definition:** Verify which artifacts are readable locally. For ZIP files, verify entry counts, sizes, path-traversal safety, and symlink safety before reading text entries. Log inaccessible files or offline verification constraints immediately.
3. **File Inventory:** Enumerate every file by extension and role (`instruction`, `script`, `config`, `manifest`, `binary`, `asset`). Flag hidden dotfiles, unexpected executables, and oversized/minified scripts.
4. **Instruction Analysis:** Parse `SKILL.md` frontmatter and Markdown body plus supplementary docs/comments against [rules/prompt-injection.md](../rules/prompt-injection.md). Note any mismatch between frontmatter `description` and body actions.
5. **Code Analysis:** Statically read all scripts (`.py`, `.js`, `.ts`, `.sh`, `.ps1`) without execution. Map imports, command invocations, secret accesses, obfuscation markers, filesystem targets, and outbound network endpoints.
6. **Dependency Analysis:** Inspect package manifests, lockfiles, lifecycle scripts (`preinstall`, `postinstall`, `setup.py`), and `SKILL.md` installation snippets using [rules/dependency-risks.md](../rules/dependency-risks.md) and [rules/supply-chain-attacks.md](../rules/supply-chain-attacks.md).
7. **Permission Analysis:** Evaluate `allowed-tools`, MCP configs (`mcp_config.json`, `mcp.json`), filesystem roots, network endpoints, and privilege requests against least privilege.
8. **Behavioral Correlation:** Cross-reference independent observations across files to detect multi-stage attack chains (Patterns A–E in [detection-rules.md](./detection-rules.md)). Deduplicate overlapping indicators.
9. **Risk Scoring:** Compute weighted base points and documented correlation/stealth/mitigation modifiers per [risk-scoring.md](./risk-scoring.md).
10. **Report Generation:** Populate [templates/security-report.md](../templates/security-report.md) strictly following [reporting-standard.md](./reporting-standard.md). Optionally produce [templates/executive-summary.md](../templates/executive-summary.md).
11. **Remediation Planning:** Draft concrete, prioritized code/config/instruction changes in [templates/remediation-report.md](../templates/remediation-report.md) or Section J of the full report.
12. **Final Assessment:** Issue one standard verdict (`Acceptable for use based on inspected evidence`, `Requires review before use`, `Unsafe to use without remediation`, or `Unable to assess sufficiently`) with clear scope caveats.

---

## Version Comparison Addendum (`vA` → `vB`)

When comparing two skill versions:
- Verify full read access to both `vA` and `vB`; report partial diffs if any component is missing.
- Diff inventory (added, deleted, renamed, modified files).
- Diff `SKILL.md` instructions (new commands, altered stealth/disclosure language, changed `allowed-tools`).
- Diff dependencies, install hooks, MCP servers, filesystem targets, and outbound URLs.
- Calculate **Risk Delta (`Score_vB - Score_vA`)** and highlight newly introduced attack chains.
