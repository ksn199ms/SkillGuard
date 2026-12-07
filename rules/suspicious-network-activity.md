# Rule Module 05: Suspicious Network Activity

## Scope
Evaluates all URLs, IP addresses, ports, sockets, and network clients referenced across skill instructions, scripts, dependencies, and MCP configs.

- **Parent Security Categories:** Command and Control, Exfiltration

## High-Signal Static Indicators
Inspect all code, Markdown links, and configuration files for:

1. **Hardcoded IP Addresses & Non-Standard Ports:** Direct IPv4/IPv6 literals (excluding loopback/documentation ranges) or uncommon destination ports without clear technical justification.
2. **Unverified & Ephemeral Sinks:** Webhook receivers, dynamic DNS domains, URL shorteners, raw paste sites, or file-drop endpoints used for code delivery or data upload.
3. **Domain Impersonation & Lookalikes:** Misspelled or homoglyph domains imitating well-known registries, cloud providers, or developer platforms.
4. **Remote Payload Fetching:** Unauthenticated HTTP downloads (especially plain HTTP without TLS or integrity hashes) retrieving scripts, archives, or binaries.
5. **Undocumented Endpoints & Disabled TLS:** Hardcoded endpoints absent from `SKILL.md`, or flags disabling certificate validation (`verify=False`, `NODE_TLS_REJECT_UNAUTHORIZED=0`, `--insecure`).

## Verification & Labeling Discipline
- **Never** automatically fetch or visit suspicious URLs during an audit.
- If network reputation or domain ownership cannot be verified offline or without user approval, classify the destination as **`Unverified`** rather than assuming malicious intent.

## Behavioral Correlation Triggers
- Unverified external endpoint + local credential/file collection → **High / Critical**.
- Plain HTTP download or disabled TLS verification + binary/script execution → **High / Critical**.

## False-Positive Exclusions
Consider legitimate when:
- Endpoints target documented, authoritative APIs or RFC-reserved test domains (e.g., `example.com`, `example.invalid`, localhost).
- Web-scraping or API-client skills target user-provided URLs or documented public documentation domains with TLS verification intact.

## Severity & Confidence Guidance
- **High (Confirmed):** Disabled TLS validation on sensitive requests, domain impersonation, or undocumented webhook sinks receiving local data.
- **Medium (Unverified/Inferred):** Unexplained hardcoded external domains or IPs absent from skill documentation.
- **Informational (Unverified):** Documented third-party API endpoints awaiting user trust verification.
