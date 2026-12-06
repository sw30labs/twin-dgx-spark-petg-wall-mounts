# ADR-0011: Published as a public Apache-2.0 single-commit release (Revision 1)

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

The design is shared as independent research.

## Decision

The whole package went out in one commit (9ae14f0, "Initial public release", September 11, 2026; README says Revision 1, September 8, 2026) under Apache-2.0, copyright Nicolas Cravino, with trademark and non-affiliation notices for NVIDIA, Noctua and Bambu Lab. The repo is public.

## Consequences

### Positive

- Clear licence and attribution for reuse.

### Negative

- No design history is in git, so the reasons for earlier revisions (for example the bolt-bore fix the audit mentions) survive only in prose.
- README mentions separate "desktop parts", which suggests a sibling design kept elsewhere (A-007).

## Alternatives considered

Not recorded.

## Evidence

- git log (single commit 9ae14f0)
- LICENSE
- README.md (header, License)
