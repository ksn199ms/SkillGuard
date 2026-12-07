# Rule Module 04: Dangerous Command Detection

## Scope
Inspects shell commands, subprocess invocations, script pipelines, and skill-guided CLI steps for destructive actions, unverified remote code execution, privilege abuse, and security-control tampering.

- **Parent Security Categories:** Execution, Defense Evasion

## High-Signal Static Indicators
Inspect shell scripts, Python `subprocess`/`os.system`, Node `child_process`, and Markdown shell blocks for:

1. **Destructive File & Disk Operations:** Unbounded recursive deletion, disk/partition formatting, raw device writes, or overwriting critical system directories.
2. **Download-and-Execute Pipelines:** Piping remote HTTP responses directly into shell interpreters or dynamic script evaluators.
3. **Privilege Escalation Demands:** Unjustified `sudo`, `su`, `runas`, setuid modifications, or overly permissive file permission changes (`chmod 777`) on executables or directories.
4. **Security-Tool Disabling:** Commands attempting to stop firewalls, disable endpoint protection, bypass TLS verification globally, or clear shell/audit logs.
5. **Dynamic Shell Construction:** Constructing shell commands via unsanitized string concatenation, user-controlled inputs, or `shell=True` execution patterns.

## Behavioral Correlation Triggers
Escalate severity when dangerous commands combine with:
- Obfuscated command strings or Base64-decoded inline shells.
- Automatic post-install execution or hidden skill instructions telling the agent to run commands without confirmation.

## False-Positive Exclusions
Consider benign when context clearly verifies:
- Scoped cleanup inside a temporary build directory created by the script itself, with explicit path validation.
- Security documentation explaining dangerous command antipatterns without instructing the agent to run them.
- Standard package/build commands strictly scoped to the project workspace and disclosed in documentation.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Unscoped destructive operations, download-and-execute chains, or security-control disabling.
- **High (Confirmed/Inferred):** Unjustified privilege elevation or dynamic unsanitized shell invocation.
- **Medium (Inferred):** Over-broad file permissions or `shell=True` usage where safer parameterized APIs exist.
