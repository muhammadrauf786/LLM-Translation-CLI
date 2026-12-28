# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: as committed the translator module does not import, verified. File contents are uploaded to a third-party model with no allowlist, size cap or warning, and unknown extensions including environment and configuration files are treated as plain text, verified with a stubbed client. The target language reaches the system prompt and output filename unvalidated, verified. Provider failures return the original text unmarked inside a celebrated output file, verified. Do not run it on secrets, client documents or production string files.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
