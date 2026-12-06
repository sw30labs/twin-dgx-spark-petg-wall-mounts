# ADR-0002: Fail-closed geometry gates run before any file is written

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Printed parts must be valid single solids that fit the printer, and the assembled set must not collide with itself, the Sparks or the fans, or block the Spark front intake.

## Decision

Before exporting, the script asserts for each part: manifold status NoError; watertight, winding-consistent and positive volume; a single connected body; minimum Z at 0 (on the bed); and footprint within 320 x 340 mm and height at most 340 mm. It then checks every pair of assembled parts, plus each part against a nominal Spark box (150 x 150 x 50.5) and a fan box, for intersection volume under 0.001 mm³, and checks that a front air zone (full width over the lower 47.5 mm) and a central 118 mm zone stay empty. source/README.md: "A failure aborts; it does not emit a partial mesh set."

## Consequences

### Positive

- Invalid meshes cannot be exported at all; the intersection results are written to `geometry_validation.json`.

### Negative

- The checks use nominal rectangular envelopes, not the real Spark rim or vent geometry; README and the audit both say lips enter the manufacturer clearance volumes locally.
- The `assembly` block of `geometry_validation.json` (pair width 440, projection 380.4, height 394, clearances) is hardcoded literals in the script, not measured from the meshes (A-002).
- Writing starts inside the per-part loop, so a later part failing its asserts can still leave earlier STLs rewritten. That partly contradicts "does not emit a partial mesh set" (inferred from code order).

## Alternatives considered

Checking manually in the slicer only.

## Evidence

- source/build_spark_wall.py (assert block, `checks`, `front_air`)
- docs/geometry_validation.json
- source/README.md
