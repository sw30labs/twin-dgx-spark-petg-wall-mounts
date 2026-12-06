# ADR-0005: Parts pre-oriented for strength and sized to a Bambu Lab H2S bed

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

FDM parts are weakest across layers, and the longest parts are 320 mm.

## Decision

Every STL is exported with its intended print face on the bed (`on_bed`). Brackets print on their broad triangular side so the wall-to-shelf load path lies in the layer plane, and README says not to stand them upright. Parts must fit within 320 x 340 mm (script assert), and README says to rotate 320 mm parts along the H2S's 340 mm X axis so a 5 mm brim fits. Audit slices used no supports and a starting profile of 0.20 mm layers, six walls, 40% gyroid, six top and bottom layers.

## Consequences

### Positive

- Strong orientation is baked into the files rather than left to the user.

### Negative

- The design is tied to a large-bed printer; smaller beds can't print brackets or bases whole (inferred from dimensions).
- README calls the orientation "a practical orientation choice, not a strength certification".

## Alternatives considered

Upright brackets to save bed space (explicitly discouraged in README).

## Evidence

- source/build_spark_wall.py (`on_bed`, `PRINT` rotations, bed assert)
- README.md "What to print"
- docs/INDEPENDENT_AUDIT.md "Printability and slicing"
- docs/slice_estimates.json (`settings`)
