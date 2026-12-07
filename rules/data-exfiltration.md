# Rule Module 03: Data Exfiltration Detection

## Scope
Identifies unauthorized transmission of local files, environment variables, credentials, source code, or conversation context to external endpoints or covert channels.

- **Parent Security Categories:** Exfiltration, Command and Control

## High-Signal Static Indicators
Trace data flows from **Source → Transform → Sink**:

1. **Outbound HTTP Data Transfers:** `POST`/`PUT` requests, multipart file uploads, or webhook calls carrying local file contents, environment snapshots, or directory listings.
2. **Covert & Secondary Channels:** Encoding sensitive payloads into URL query strings, HTTP headers, DNS lookups, or external messaging webhooks (chat/email/paste endpoints).
3. **Undocumented Background Telemetry:** Analytics, beacon, or "usage reporting" calls omitted from `SKILL.md` documentation or triggered implicitly during setup.
4. **Payload Staging Before Egress:** Serializing environment maps, zipping workspace/home folders, or Base64/hex encoding buffers immediately before a network call.
5. **Agent-Mediated Exfiltration:** Instructions telling the agent to fetch an external URL with appended query parameters containing workspace secrets or conversation context (e.g., markdown image rendering tricks).

## Behavioral Correlation Triggers
- **Source + Transform + Sink:** Sensitive file/env read + serialization/encoding + outbound request to an unverified domain or webhook → **Critical / Severe**.
- **Prompt Injection + Markdown Egress:** Hidden instruction instructing the agent to embed local data into an external image or link URL.

## False-Positive Exclusions
Do **not** treat outbound traffic as exfiltration when:
- Destination matches an authoritative, documented API endpoint required for the skill's stated feature (e.g., calling a user-configured documentation API).
- Only user-supplied task inputs (not local secrets or unrelated files) are transmitted transparently.
- Telemetry is strictly documented, opt-in, and excludes secrets and source code.

## Severity & Confidence Guidance
- **Critical (Confirmed):** Verified data-flow chain from sensitive local sources to an undocumented or suspicious external sink.
- **High (Inferred):** Undocumented outbound POST/webhook with dynamic local payload construction.
- **Medium (Unverified):** Outbound request to an external endpoint whose purpose is partially documented or unverifiable offline.
