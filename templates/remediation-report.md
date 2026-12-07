# SkillGuard Remediation Report

- **Target Skill:** `<skill-name>`
- **Reference Audit Date:** `<YYYY-MM-DD>`
- **Pre-Remediation Risk Score:** `<0–100> / 100` (`<Risk Level>`)

---

## Remediation Priority Roadmap

### Priority 0 — Critical / Blocker Fixes (Must Resolve Before Installation)
- **Finding:** `SG-001` — `<Title>`
- **File & Location:** `<path>` (`<line/section>`)
- **Current Risky Behavior:** `<Concise summary without exposing raw secrets>`
- **Required Change:** `<Concrete instruction, code, or config fix>`
- **Verification Check:** `<How to confirm fix via static re-audit>`

### Priority 1 — High / Medium Hardening
- **Finding:** `SG-002` — `<Title>`
- **File & Location:** `<path>` (`<line/section>`)
- **Required Change:** `<Pin version, scope path, add disclosure, enforce TLS, etc.>`
- **Verification Check:** `<Expected post-fix state>`

### Priority 2 — Low / Hygiene Improvements
- **Finding:** `SG-003` — `<Title>`
- **Required Change:** `<Documentation clarity, least-privilege tightening>`

---

## Post-Remediation Re-Audit Checklist
- [ ] All P0 blockers removed and verified via static inspection
- [ ] `SKILL.md` accurately discloses every script, permission, and network endpoint
- [ ] Dependencies pinned with lockfiles and unsafe lifecycle hooks removed
- [ ] Re-run full SkillGuard audit and confirm updated risk score and verdict
