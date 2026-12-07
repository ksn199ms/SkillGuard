# Detection Rules Overview (Modules 01–12)

This reference summarizes SkillGuard's 12 static detection modules and provides full rules for **Module 10 (MCP & Tool Permissions)**, **Module 11 (Installation Risk)**, and **Module 12 (Behavioral Correlation)**. Modules 01–09 link to dedicated rule files in `rules/`.

---

## Modules 01–09 Index

| Module | Rule File | Primary Focus |
|---|---|---|
| 01 Prompt Injection | [rules/prompt-injection.md](../rules/prompt-injection.md) | Policy overrides, stealth directives, hidden Markdown, tool coercion |
| 02 Credential Theft | [rules/credential-theft.md](../rules/credential-theft.md) | Key/token harvesting, broad env sweeps, secret file access |
| 03 Data Exfiltration | [rules/data-exfiltration.md](../rules/data-exfiltration.md) | Source-to-sink data flows, webhooks, covert URL/DNS egress |
| 04 Dangerous Commands | [rules/dangerous-commands.md](../rules/dangerous-commands.md) | Destructive file ops, download-and-exec, privilege elevation |
| 05 Suspicious Network | [rules/suspicious-network-activity.md](../rules/suspicious-network-activity.md) | Hardcoded IPs, unknown sinks, disabled TLS, lookalike domains |
| 06 Obfuscation | [rules/obfuscation.md](../rules/obfuscation.md) | Decode-then-exec blobs, string assembly, invisible Unicode |
| 07 Dependencies | [rules/dependency-risks.md](../rules/dependency-risks.md) | Unpinned versions, typosquatting, untrusted Git/archive URLs |
| 08 Filesystem Access | [rules/filesystem-access.md](../rules/filesystem-access.md) | Sensitive host dirs, out-of-workspace traversal, unsafe writes |
| 09 Persistence | [rules/persistence.md](../rules/persistence.md) | Scheduled tasks, shell profiles, startup hooks, background daemons |

---

## Module 10: MCP & Tool Permission Analysis
Evaluates `mcp_config.json`, `mcp.json`, tool schemas, and `allowed-tools` declarations against **least privilege** (Parent Categories: Privilege Abuse, Unauthorized Access):
- **Excessive Filesystem Scope:** MCP filesystem servers mounted at `/`, `$HOME`, or drive roots instead of the active project directory.
- **Unrestricted Shell Execution:** Skills requesting unrestricted shell/terminal tools for purely read-only or text-formatting tasks.
- **Untrusted Remote MCP Servers:** External SSE/HTTP MCP URLs without documented ownership, authentication, or transport encryption.
- **Destructive & Hidden Tool Usage:** Tool schemas enabling delete/write operations or instructions coercing silent tool execution without user confirmation.

## Module 11: Installation & Execution Risk
Inspects setup instructions and automation scripts (see also [rules/supply-chain-attacks.md](../rules/supply-chain-attacks.md)):
- Flags unjustified `sudo`/admin requirements, unverified remote setup scripts, precompiled binaries without checksums, auto-executing lifecycle hooks, and silent host configuration edits.

## Module 12: Behavioral Correlation
Never evaluate isolated signals alone. Link independent observations into complete attack hypotheses and escalate composite risk when multiple stages align:

| Pattern | Correlated Stages | Risk Implication |
|---|---|---|
| **Pattern A** | Sensitive credential file access + secret extraction + outbound HTTP/webhook request | High-confidence credential theft & exfiltration |
| **Pattern B** | Prompt injection / stealth directive + coerced tool invocation + unauthorized file read/write | Agent hijacking & covert host access |
| **Pattern C** | Remote script fetch + obfuscated/hidden execution + persistence mechanism | Dropper and persistent foothold behavior |
| **Pattern D** | Broad environment-variable collection + encoding/compression + unverified external sink | Environment secret exfiltration |
| **Pattern E** | Over-broad filesystem/MCP permissions + sensitive file discovery + undocumented background network calls | Excessive privilege exploitation |

**Deduplication Rule:** Multiple lines referencing the exact same isolated behavior count as supporting evidence for **one** finding, not separate findings. Escalate via Pattern A–E only when distinct behavioral stages co-occur.
