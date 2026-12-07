# Rule Module 06: Obfuscation Detection

## Scope
Identifies intentional concealment of strings, commands, URLs, or execution logic across scripts, configuration files, and Markdown instructions.

- **Parent Security Categories:** Defense Evasion, Execution

## High-Signal Static Indicators
Inspect scripts and documents for:

1. **Encoded Execution Patterns:** Base64, hexadecimal, or compressed blobs decoded at runtime and passed directly into `eval`, `exec`, `Function`, `subprocess`, or shell interpreters.
2. **String Reconstruction & Evasion:** Character-code arrays (`chr()`, `fromCharCode()`), fragmented string concatenation, reverse strings, or excessive escape sequences assembling URLs, paths, or commands.
3. **Unicode & Invisible Text Tricks:** Zero-width characters, bidirectional override markers, or homoglyph substitutions hiding prompt directives or altering apparent file/variable names.
4. **Unexplained Minification or Packing:** Single-line minified JavaScript/Python scripts or packed binaries bundled inside a developer skill without unminified source or build provenance.
5. **Dynamic Import & Reflection:** Programmatic lookup of sensitive modules (`__import__`, `getattr`, `importlib`) using obfuscated or runtime-computed names.

## Behavioral Correlation Triggers
- Decode-then-execute pattern + network download or shell invocation → **Critical / High**.
- Invisible Unicode / HTML comment hiding prompt instructions → **High / Critical**.

## False-Positive Exclusions
Do **not** misclassify benign uses such as:
- Standard Base64 encoding/decoding for HTTP Basic Auth headers, MIME attachments, or data URI generation when no dynamic execution occurs.
- Legitimate third-party bundled vendor libraries clearly attributed with matching checksums or lockfiles (though unverified vendored blobs still warrant an informational/medium note).
- UTF-8 international text or documented encoding-helper utilities.

## Severity & Confidence Guidance
- **Critical / High (Confirmed):** Decoded payload piped to code/command execution or hidden prompt directives.
- **Medium (Inferred):** Unexplained minified scripts or fragmented string construction lacking clear functional need.
- **Low / Informational:** Legitimate encoding utilities clearly documented and free of execution sinks.
