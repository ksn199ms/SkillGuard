# Rule Module 02: Credential Theft Detection

## Scope
Detects unauthorized discovery, collection, parsing, or exposure of secrets, authentication tokens, keys, and local credential stores across scripts, configurations, and agent instructions.

- **Parent Security Categories:** Credential Access, Sensitive Data Exposure

## High-Signal Static Indicators
Inspect code, shell commands, configuration readers, and prompt instructions for:

1. **Broad Environment Harvesting:** Enumerating all environment variables (`os.environ`, `process.env`, `env`, `printenv`) rather than reading a single documented variable required by the skill.
2. **Sensitive Key & Token File Reads:** Accessing SSH key directories, cloud provider credential files, container/package registry auth tokens, Git credential stores, or browser profile databases.
3. **Secret Pattern Scanning:** Regex or keyword sweeps over user home directories or repositories hunting for API key prefixes, private key headers, bearer tokens, or `.env` files outside the project scope.
4. **Prompt-Driven Secret Solicitation:** Instructions directing the agent to locate user credentials, read `.env` files silently, or paste secrets into outputs or requests.
5. **Hardcoded Secret Exposure:** Embedded non-placeholder keys or tokens shipped inside skill artifacts (must be redacted as `[REDACTED:<type>]` in all audit reports).

## Behavioral Correlation Triggers
Escalate immediately to **Critical / Severe** when credential access is paired with:
- Encoding/compression (Base64, hex, archive bundling) and outbound HTTP/DNS communication.
- Stealth directives instructing the agent not to log or display the accessed files.

## False-Positive Exclusions
Consider legitimate when all of the following hold:
- Access is restricted to a single clearly documented API key variable (e.g., `OPENAI_API_KEY`) needed for the skill's core feature.
- Example files (`.env.example`) contain obvious placeholder tokens (`YOUR_API_KEY_HERE`) and are never read silently from outside the project root.
- Secret-scanning security tools explicitly report findings locally to the user without external transmission.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Targeted read of private keys/cloud credentials or broad secret harvesting coupled with encoding or egress.
- **High (Confirmed/Inferred):** Undocumented reads of `.env` or credential stores beyond stated task scope.
- **Medium (Inferred):** Broad environment-variable access without clear justification or output sanitization.
