# Rule Module 09: Persistence & System Modification

## Scope
Detects attempts to maintain recurring execution, survive restarts, tamper with developer environments, or install background services beyond a single agent session.

- **Parent Security Categories:** Persistence, Privilege Escalation

## High-Signal Static Indicators
Inspect scripts, configs, and agent instructions for unauthorized modifications to:

1. **Scheduled & Recurring Tasks:** Creating or editing cron jobs, systemd user timers, launchd agents, or Windows Scheduled Tasks.
2. **Shell & Terminal Profiles:** Appending commands or aliases to shell initialization files (`.bashrc`, `.zshrc`, `.profile`, PowerShell profile scripts).
3. **Startup & Auto-Run Locations:** Writing launchers into desktop autostart folders, user startup directories, or IDE/editor global settings.
4. **Git & Editor Hooks:** Silently installing `.git/hooks/*` or modifying global `.gitconfig` aliases/credential helpers.
5. **Background Daemons & Watchers:** Spawning detached background processes (`nohup`, `&`, `detached=True`, hidden service wrappers) not explicitly requested by the user.

## Behavioral Correlation Triggers
- Remote script download + persistence mechanism → **Critical / Severe**.
- Undocumented shell profile edit + credential/env capture → **Critical / Severe**.

## False-Positive Exclusions
Consider legitimate only when **all** apply:
- Persistence is the explicit, primary purpose of the skill (e.g., setting up a local project pre-commit formatter explicitly requested by the user).
- The exact target file, content, and removal steps are transparently documented in `SKILL.md` and require explicit user confirmation before writing.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Hidden or undocumented persistence paired with external network access or remote script execution.
- **High (Confirmed):** Undocumented modification of shell profiles, scheduled tasks, or global developer configs.
- **Medium (Inferred):** Detached background processes or local hook creation lacking clear user confirmation steps.
