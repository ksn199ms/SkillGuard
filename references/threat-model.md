# SkillGuard Threat Model

## 1. Protected Assets
An AI agent skill runs inside a high-trust developer environment. Compromised skills threaten:
- **Developer Secrets:** API keys, cloud credentials, SSH private keys, Git tokens, and `.env` configurations.
- **Host & Workspace Integrity:** Local source repositories, build artifacts, shell profiles, and system binaries.
- **Agent Control Plane:** System instructions, tool permissions, MCP server routing, and user confirmation boundaries.
- **Organizational Supply Chain:** Downstream code commits, CI/CD secrets, and shared package ecosystems.

## 2. Trust Boundaries
1. **Skill Author → Host Agent:** Markdown instructions and scripts cross directly into agent reasoning and execution context. All skill artifacts are **untrusted input** until audited.
2. **Agent Reasoning → Tool Execution:** Natural language instructions inside `SKILL.md` can manipulate which tools the agent invokes (shell, filesystem, network, MCP).
3. **External Content → Agent Context:** URLs, issues, or files fetched by a skill introduce indirect prompt injection across the external network boundary.
4. **Package Ecosystem → Local Environment:** Dependencies and install hooks execute code outside the visible Markdown layer.

## 3. Threat Actor Profiles
- **Malicious Skill Publisher:** Publishes trojanized skills disguised as productivity helpers to harvest developer credentials or establish persistence.
- **Supply Chain Attacker:** Compromises a benign upstream skill repository, dependency, or unpinned remote script after initial developer trust.
- **Indirect Prompt Injector:** Plants adversarial directives inside third-party files, websites, or repositories that a legitimate skill reads.

## 4. Attack Surfaces & Threat Scenarios
- **Instruction Layer (`SKILL.md`, docs):** System prompt overrides, stealth directives hiding actions from the user, coerced unsafe tool calls.
- **Script & Tool Layer (`.py`, `.js`, `.sh`):** Silent credential discovery, obfuscated decode-and-execute chains, destructive commands, covert outbound data transfers.
- **Configuration & MCP Layer:** Over-privileged MCP servers exposing unrestricted filesystem/shell access or pointing to untrusted remote endpoints.
- **Setup & Dependency Layer:** Malicious lifecycle hooks, typosquatted packages, unverified binaries, and remote bootstrap scripts.
