# Platform Compatibility & Installation Guide

SkillGuard conforms to the open **Agent Skills specification** (`SKILL.md` YAML frontmatter + Markdown instructions + progressive disclosure via `references/`, `rules/`, and `templates/`). It uses zero external runtime binaries or paid APIs, relying purely on the host agent's native file-reading and text-search capabilities.

---

## 1. Compatibility Matrix

| Platform | Skill Discovery Paths | Frontmatter Compatibility | Native Tooling Notes |
|---|---|---|---|
| **Claude Code** | Project: `.claude/skills/skillguard/`<br>Personal: `~/.claude/skills/skillguard/` | `name`, `description`, `license`, `compatibility`, `metadata` supported | Reads `SKILL.md` on activation; loads `references/` and `rules/` on demand. |
| **Cursor** | Project: `.cursor/skills/skillguard/`<br>Personal: `~/.cursor/skills/skillguard/` | `name`, `description`, `license`, `metadata` supported | Auto-discovers via description or manual `/skillguard` invocation in Agent chat. |
| **OpenAI Codex** | Project: `.agents/skills/skillguard/`<br>User/Home: `~/.agents/skills/skillguard/` | Open Agent Skills standard (`name` ≤ 64 chars, `description` ≤ 1024 chars) | Loads `name` + `description` at startup; loads body and references on demand. |
| **Antigravity / Other Agent Skills Hosts** | Project: `.agents/skills/skillguard/` (or `.agent/skills/skillguard/`)<br>Global: platform skill root | Full open Agent Skills frontmatter compatibility | Supports progressive disclosure across `references/`, `rules/`, and `templates/`. |

> **Portability Design Choice:** SkillGuard omits platform-specific `allowed-tools` constraints in `SKILL.md` frontmatter because tool identifiers differ across Claude Code, Cursor, Codex, and other hosts. Security boundaries (read-only static inspection, no target execution) are enforced directly in SkillGuard's behavioral instructions.

---

## 2. Platform Installation Instructions

Clone or copy the `SkillGuard` directory into the target platform's `skills/skillguard/` folder:

### Claude Code
```bash
# Project-level
mkdir -p .claude/skills && cp -R /path/to/SkillGuard .claude/skills/skillguard

# Personal (all projects)
mkdir -p ~/.claude/skills && cp -R /path/to/SkillGuard ~/.claude/skills/skillguard
```

### Cursor
```bash
# Project-level
mkdir -p .cursor/skills && cp -R /path/to/SkillGuard .cursor/skills/skillguard

# Personal (all projects)
mkdir -p ~/.cursor/skills && cp -R /path/to/SkillGuard ~/.cursor/skills/skillguard
```

### OpenAI Codex / Agent Skills Standard
```bash
# Project-level
mkdir -p .agents/skills && cp -R /path/to/SkillGuard .agents/skills/skillguard
```

### Windows PowerShell (Any Platform)
```powershell
# Example: Install into current project's .agents/skills/skillguard
New-Item -ItemType Directory -Path ".agents\skills" -Force | Out-Null
Copy-Item -Path "D:\SkillGuard" -Destination ".agents\skills\skillguard" -Recurse -Force
```

---

## 3. Known Platform Differences & Limitations
- **GitHub URL Inspection:** Platforms without web-fetch or git-clone access cannot inspect remote URLs directly; in those environments, ask the user to clone locally or provide the files.
- **ZIP Archives:** Host environments lacking safe archive inspection tools (e.g., read-only sandboxes without `unzip -l` or Python `zipfile` inspection) must request extracted files rather than guessing archive contents.
- **Invocation Syntax:** Some platforms auto-trigger via prompt matching (`"Audit this skill"`), while others also allow slash invocation (`/skillguard`).
