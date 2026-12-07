# Rule Module 07B / 11: Supply Chain & Installation Risk

## Scope
Analyzes installation workflows, lifecycle hooks, bundled binaries, and post-install automation across the entire skill package.

- **Parent Security Categories:** Supply Chain Compromise, Initial Access

## High-Signal Static Indicators
Inspect `package.json` scripts, `setup.py`, `Makefile`, `Dockerfile`, install scripts, and `SKILL.md` setup sections for:

1. **Lifecycle Hook Execution:** `preinstall`, `install`, `postinstall`, custom `setuptools` `cmdclass`, or `.git/hooks` entries executing shell commands or network fetches automatically.
2. **Remote Bootstrap Scripts:** Installation guides instructing users or agents to download and execute remote setup scripts without cryptographic verification.
3. **Unverified Prebuilt Binaries:** Compiled executables, `.whl`/`.so`/`.dll`/`.exe` artifacts, or opaque blobs included directly in the skill repository without source or reproducible checksums.
4. **Silent Setup Modifications:** Install steps modifying global PATH, shell profiles, IDE extensions, or system certificates without explicit disclosure.
5. **Elevated Install Privileges:** Requiring `sudo` or administrator terminals for a purely local text/code skill.

## Behavioral Correlation Triggers
- Post-install script + remote binary download or environment read → **Critical**.
- Unverified binary + undocumented network calls → **High / Critical**.

## False-Positive Exclusions
- Standard build/compile hooks (`tsc`, `pytest`, documented local asset build) using only local workspace dependencies and disclosed clearly in documentation.
- Official package manager install commands (`npm ci`, `pip install -r requirements.txt`) targeting pinned manifests without remote shell piping.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Lifecycle hooks executing remote payloads, harvesting secrets, or establishing persistence.
- **High (Confirmed):** Unverified executable binaries or unverified remote setup scripts in installation steps.
- **Medium (Inferred):** Undocumented auto-execution or elevated privileges during setup.
