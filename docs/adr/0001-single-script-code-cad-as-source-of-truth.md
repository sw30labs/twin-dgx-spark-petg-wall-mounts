# ADR-0001: A single Python code-CAD script (manifold3d + trimesh) is the editable source; STLs are generated

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

The project designs eleven unique printable parts for wall-mounting two NVIDIA DGX Sparks and two Noctua NF-A12x15 fans, and needs reproducible geometry.

## Decision

All geometry is built in `source/build_spark_wall.py`, in millimetres, using manifold3d boolean solids (`Manifold`, `CrossSection`, extrusions, batch unions) and converted to trimesh meshes for checks and export. A short block of named constants at the top (`W`, `D`, `SHIFT_Y`, `DECK_TOP`, `CASE_Y`, `PAIR_CENTRES`) sets the main dimensions. Running the script writes `print/*.stl`, `docs/geometry_validation.json` and the reference `docs/twin_spark_wall_assembly.glb`. README calls the STLs "the canonical meshes" and the script "the editable model". Dependencies are pinned in `source/requirements.txt`.

## Consequences

### Positive

- Geometry can be reviewed as code and regenerated deterministically.
- Booleans on manifold solids give watertight meshes by construction.

### Negative

- The script is dense (one-letter helpers, many literal coordinates) and hard to change safely without the validation gates (ADR-0002).
- As committed, the script rebinds `PRINT` from the output directory `Path` to the dict of parts and then calls `m.export(PRINT/(name+'.stl'))`. Read literally, that is a dict divided by a string, which would raise TypeError at the first export (A-001). Regeneration has not been run here.
- Slice reports, previews, the hole template, the audit and SHA256SUMS are made outside this script and go stale on any geometry change (source/README.md says so).

## Alternatives considered

GUI CAD (Fusion, Onshape) or OpenSCAD. No record of why manifold3d was chosen.

## Evidence

- source/build_spark_wall.py
- source/README.md
- source/requirements.txt
- README.md "Validation and regeneration"
- commit 9ae14f0
