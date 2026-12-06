# ADR-0007: Released as an explicitly unrated digital prototype, with a staged physical validation protocol

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Wall-mounting computers on printed plastic is a safety-relevant structural job, and no physical testing had been done at release.

## Decision

README, the script docstring, the audit and `geometry_validation.json` (`physical_validation`) all say the design is unprinted, with no fit, proof-load, creep or thermal measurements and no certified rating. README sets a staged protocol: test the empty module on the wall, add a 1.2 kg dummy, then twice the total service mass for 48 hours with deflection checks at 0, 1, 24 and 48 hours, then several warm days at 1.2 kg, and only then the computers, followed by a thermal A/B comparison. Apache-2.0 "no warranty" text and non-affiliation notices accompany it.

## Consequences

### Positive

- Clear limits for anyone reusing a public design; the protocol screens obvious weaknesses.

### Negative

- The protocol is written down but not automated or recorded in the repo; physical status after release is unknown (A-010).

## Alternatives considered

Waiting for physical tests before publishing; not taken (Revision 1 published as digital-only).

## Evidence

- README.md (intro, "Before using the wall mounts with the Sparks", License)
- source/build_spark_wall.py (docstring, `physical_validation`)
- docs/INDEPENDENT_AUDIT.md (intro)
