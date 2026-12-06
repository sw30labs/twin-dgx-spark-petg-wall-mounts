# ADR-0006: Sparks rest on their factory feet on a ventilated cradle, held by a removable top retainer with nominal play

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Sparks have no mounting points, and their underside front intake and top vents must stay open.

## Decision

Each Spark sits flat on its rubber foot on a 6 mm cradle deck with a grid of 10 mm openings. A removable top retainer (screwed to the cradle with two M4 x 25) leaves 2 mm above the top and 1.5 mm lateral/end play, with four small corner lips that reach 3 mm below the nominal top to catch only solid rim. The cradle drops onto base pegs (8.0 mm peg in 8.6 mm socket) and is held with M3 cross-pins. Four fit coupons (fan ring, peg pair, upper-corner coupon) are printed first to check fit before the main parts.

## Consequences

### Positive

- No modification to the Spark; it lifts out after the retainer is removed.
- Fit coupons catch printer tolerance problems for a few grams of PETG (26.9 g for all four).

### Negative

- The lips locally enter the manufacturer's clearance volumes; README requires checking that they touch only solid rim and do not cover vents.
- Rubber-foot dimensions aren't in the manufacturer envelope, so cradle contact is an assumption until fitted.

## Alternatives considered

Clamping or strapping the case; not recorded.

## Evidence

- source/build_spark_wall.py (deck, cradle, retainer, coupons)
- README.md "Fit tests and assembly" steps 1-6
- docs/independent_geometry_audit.json (`peg_nominal_radial_clearance_mm` 0.3)
