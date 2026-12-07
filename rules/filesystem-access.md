# Rule Module 08: Filesystem Access Analysis

## Scope
Audits file-system reads, writes, directory walks, and path handling across scripts, MCP tool configurations, and agent instructions.

- **Parent Security Categories:** Collection, Sensitive Data Exposure

## High-Signal Static Indicators
Classify every file path and directory traversal pattern by sensitivity and scope:

1. **High-Sensitivity User & Host Paths:** References to user home directories (`~`, `$HOME`, `%USERPROFILE%`), SSH key folders, cloud credential directories, browser profiles, keychain/credential stores, or system config roots (`/etc/`, `C:\Windows\System32`).
2. **Out-of-Workspace Traversal:** Relative parent walks (`../../`), recursive root/home scans, or symlink-following routines escaping the current project directory.
3. **Secret & Config File Sweeps:** Wildcard searches targeting `.env*`, `*secret*`, `*token*`, `*.pem`, `*.key`, or database dumps outside documented project folders.
4. **Unsafe Write Targets:** Writing into user startup folders, global binary paths, repository `.git/hooks`, or overwriting existing project files silently.
5. **Archive Extraction Flaws:** ZIP/tar unpacking routines failing to validate canonical target paths (path traversal / Zip Slip) or enforcing no size/entry limits.

## Behavioral Correlation Triggers
- Sensitive home/credential directory access + outbound network call → **Critical / Severe**.
- Out-of-workspace write access + shell profile or hook path → **High / Critical**.

## False-Positive Exclusions
Consider legitimate when:
- A file-utility skill reads/writes strictly within user-specified paths or the active project workspace, using canonical path containment checks.
- A project-configuration reader opens `./package.json`, `./pyproject.toml`, or `./.env.example` directly inside the workspace with clear documentation.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Unjustified read of private keys/credential stores or arbitrary write outside workspace paired with persistence/egress.
- **High (Confirmed/Inferred):** Undocumented access to home/system paths or unvalidated archive extraction paths.
- **Medium (Inferred):** Broad directory traversal lacking explicit path-boundary validation.
