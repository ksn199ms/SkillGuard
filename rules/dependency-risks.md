# Rule Module 07A: Dependency Risk Analysis

## Scope
Evaluates package manifests, lockfiles, and skill-mandated dependency installations for integrity, provenance, and unnecessary exposure.

- **Parent Security Categories:** Supply Chain Compromise, Vulnerable Components

## High-Signal Static Indicators
Inspect `package.json`, `requirements.txt`, `pyproject.toml`, `Cargo.toml`, `go.mod`, and `SKILL.md` install blocks for:

1. **Unpinned & Floating Versions:** Wildcards (`*`, `latest`), open upper bounds, or missing lockfiles permitting silent upstream swaps.
2. **Typosquatting & Name Confusion:** Package names subtly mimicking popular ecosystem libraries (single-character edits, swapped hyphens/underscores, scope mismatches).
3. **Untrusted & Direct Sources:** Dependencies pointing to raw archive URLs, unpinned Git branches, custom registry mirrors, or private/internal-looking names (dependency confusion risk).
4. **Excessive or Privileged Packages:** Heavy native/system packages or network libraries absent from the skill's stated purpose.
5. **Unverified Package Advice in Prompts:** `SKILL.md` instructions directing the agent or user to `pip install` or `npm install` obscure third-party tools globally without version pins.

## Verification Discipline
- Never accuse an unfamiliar package of being malicious based solely on its name.
- When online verification is unavailable, mark package provenance/vulnerability checks as **`Unverified`** and recommend registry verification before installation.

## Behavioral Correlation Triggers
- Unpinned/typosquatted dependency + lifecycle install script (`postinstall`, `setup.py` custom commands) → **High / Critical**.

## False-Positive Exclusions
- Internal or domain-specific packages explicitly documented with matching repository provenance.
- Standard ecosystem libraries with pinned versions or lockfiles aligned with the skill's stated functionality.

## Severity & Confidence Guidance
- **High (Confirmed/Inferred):** Direct archive/untrusted Git URLs without integrity hashes, or clear typosquatting targeting core libraries alongside install hooks.
- **Medium (Confirmed):** Unpinned floating dependencies or undocumented external package installations.
- **Low / Informational (Unverified):** Legitimate-looking unfamiliar packages requiring online registry check.
