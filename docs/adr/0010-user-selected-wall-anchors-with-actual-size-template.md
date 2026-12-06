# ADR-0010: Wall attachment: fixed hole pattern through 16 mm flanges, anchors chosen by the installer

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Wall construction varies (studs, drywall thickness, cavities), and a published design can't know the substrate.

## Decision

Each module has six 5.5 mm holes through 16 mm PETG wall flanges in two columns at X = ±78 mm, Z = -25/-115/-205 mm (inner columns of the pair 64 mm apart, 90 mm vertical pitch), with 14 mm wall washers. The design doesn't specify anchors: use framing screws where there are studs and properly selected cavity/toggle fixings elsewhere, never bare-gypsum screws. `docs/wall_hole_template.pdf` gives an actual-size A4 template per module with a 100 mm calibration bar.

## Consequences

### Positive

- Avoids implying a load rating for an unknown wall.

### Negative

- Safety depends on the installer's anchor choice; README forbids adding single-anchor ratings together to claim a shelf rating.

## Alternatives considered

Specifying a particular anchor; deliberately not done.

## Evidence

- README.md "Drywall attachment"
- source/build_spark_wall.py (`wall_holes`, `wall_hole_centres_per_module_x_z_mm`)
- docs/INDEPENDENT_AUDIT.md (wall-hole and driver clearances)
