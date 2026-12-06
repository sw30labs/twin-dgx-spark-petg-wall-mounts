# ADR-0004: Sparks mounted with their exhaust facing the room, and wall-side fans blowing toward them

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

The target bay is 18 in (457.2 mm) wide. NVIDIA documents 100 mm front, 20 mm side and 400 mm rear clearance, so a Spark plus front and rear clearance needs 650 mm along its airflow axis, which doesn't fit across the bay.

## Decision

Each Spark's airflow axis runs perpendicular to the wall: front intake toward the wall, rear exhaust and ports toward the room. A Noctua NF-A12x15 sits in a guided cassette 60 mm from the wall and blows through an unsealed guide that ends 100 mm before the Spark front. The two modules sit 220 mm apart on centres with a 70 mm case gap, so neither exhaust feeds the other's intake. The design asks for at least 400 mm of open room beyond the exhaust (about 773 mm from the wall).

## Consequences

### Positive

- Fits the 457.2 mm bay (440 mm pair width, about 8.6 mm margin each side) and uses room depth for exhaust clearance.

### Negative

- Needs a clear zone of about 773 mm from the wall in front of the desk area.
- No cooling benefit is established; README asks for a staged fans-off/low/medium/full comparison.
- The 60 mm gap behind the fan guards is the design's own allowance, not an NVIDIA figure.

## Alternatives considered

Airflow parallel to the wall (rejected: 650 mm needed versus 457 mm available, per README).

## Evidence

- README.md "Why the airflow faces the room" (cites NVIDIA Quick Start Guide)
- README.md "Fit in a workspace"
- source/build_spark_wall.py (`STATS['assembly']`, `cassette_position`, `guard_position`)
