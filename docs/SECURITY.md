# Security & Trust Boundaries

This is an educational engineering codebase, not a security certification.

## Input validation
- Validate dimensions, coordinates, costs and identifiers at public boundaries.
- Bound user-controlled collection sizes and recursion depth where relevant.
- Treat imported level files and save files as untrusted input.
- Reject malformed or unsupported schema versions clearly.

## Persistence
- Do not deserialize untrusted data with pickle or executable object formats.
- Prefer documented data-only formats such as JSON.
- Validate loaded data before mutating live engine state.
- Never commit credentials, tokens or personal data in fixtures or logs.

## Supply chain
- Prefer the standard library where practical.
- Review and pin third-party dependencies if introduced.
- Preserve license notices and provenance for external material.

Report reproducible security issues privately to the maintainer before publishing exploit details.
