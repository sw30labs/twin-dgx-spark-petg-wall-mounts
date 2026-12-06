# ADR-0008: Independent geometry reconstruction and real slicer runs as a separate verification layer

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Self-checks inside the generator could share its blind spots, and print time and material need real numbers.

## Decision

The STLs were checked again independently (rebuilt from the exported files) for fastener stacks, driver and washer access, peg clearance, envelopes and load path (`docs/independent_geometry_audit.json`, 637 assembly/fastener checks). Each of the 11 unique parts was sliced in Bambu Studio 02.08.02.61 with H2S / Generic PETG / Textured PEI presets in an isolated settings directory (`docs/slice_estimates.json`, with each STL's SHA-256). The audit found incomplete bracket bolt bores, and the final model extends them through the rail. Totals: 2580.9 g and about 81 h 50 min for the pair (2607.8 g with coupons).

## Consequences

### Positive

- Catches defects the generator missed (the bolt-bore finding); the estimates are tied to exact mesh hashes.

### Negative

- The audit and slicing tooling isn't in the repo, so it can't be re-run from here (A-004). Who or what performed the "independent" audit isn't recorded (A-003).

## Alternatives considered

Trust the generator's asserts alone.

## Evidence

- docs/INDEPENDENT_AUDIT.md
- docs/independent_geometry_audit.json (keys)
- docs/slice_estimates.json (`slicer`, `settings`, `stl_sha256`)
