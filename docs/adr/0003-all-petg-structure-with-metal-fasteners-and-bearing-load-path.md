# ADR-0003: All structural parts in PETG, ordinary metal fasteners, and load carried by bearing surfaces

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Two Sparks (about 1.2 kg each) sit on cantilevered shelves about 380 mm from the wall, and the parts must be printable at home.

## Decision

Every structural part is PETG (script docstring: "All structure PETG, ordinary metal fasteners"). Joints use M3, M4 and M5 machine screws, nuts and washers. Load path: factory foot, then the 6 mm ventilated cradle deck, four cradle legs onto two 20 x 20 mm base beams, the bracket top rails and triangular webs, the 16 mm wall flanges, and finally the wall fixings. Broad bracket shoulders bear the weight, not the bolts ("Broad bracket shoulders, not bolts, bear weight"). The M3 cross-pins retain the cradle, and the top retainer captures the machine rather than holding it up.

## Consequences

### Positive

- Standard hardware only; the bolt stacks are checked in the audit (for example M5 x 50: 44 mm stack, about 6 mm beyond the nut).

### Negative

- PETG creep under sustained warm load is unknown; the design states no certified rating.
- Rear cradle legs act 40.4 mm beyond the bracket noses, so the base beams carry a short cantilever (audit: "not supported directly beneath all four cradle legs").

## Alternatives considered

Not recorded. Why PETG rather than another filament isn't stated (A-006).

## Evidence

- source/build_spark_wall.py (docstring, base/bracket comments)
- docs/INDEPENDENT_AUDIT.md "Actual load path"
- docs/independent_geometry_audit.json (`load_path`, `base_bolt_stack_mm`)
- README.md "Screws and other hardware"
