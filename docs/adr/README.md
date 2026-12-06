# Architecture Decision Records

Retrospective ADRs for **twin-dgx-spark-petg-wall-mounts** (PETG wall mounts for two NVIDIA DGX Sparks), written 2026-12-06 from a full read of `main` at 9ae14f0: the CAD generator, all READMEs, the audit, the JSON reports (by structure), the manifest and the single commit. Binary meshes, images, the GLB, the PDF and the generated HTML viewer were checked by name, hash and structure only.

Format: Title; Status; Context; Decision; Consequences (positive/negative); Alternatives considered; Evidence. Anything inferred is labelled and logged in [../assumptions.md](../assumptions.md).

These files are not listed in `SHA256SUMS.txt`, which covers the release artefacts (see A-009).

| ADR | Title | Status |
|-----|-------|--------|
| [0001](0001-single-script-code-cad-as-source-of-truth.md) | A single Python code-CAD script (manifold3d + trimesh) is the editable source; STLs are generated | Accepted (retrospective) |
| [0002](0002-fail-closed-geometry-validation-gates.md) | Fail-closed geometry gates run before any file is written | Accepted (retrospective) |
| [0003](0003-all-petg-structure-with-metal-fasteners-and-bearing-load-path.md) | All structural parts in PETG, ordinary metal fasteners, and load carried by bearing surfaces | Accepted (retrospective) |
| [0004](0004-exhaust-faces-room-with-wall-side-fans.md) | Sparks mounted with their exhaust facing the room, and wall-side fans blowing toward them | Accepted (retrospective) |
| [0005](0005-print-orientation-for-layer-plane-load-and-h2s-bed.md) | Parts pre-oriented for strength and sized to a Bambu Lab H2S bed | Accepted (retrospective) |
| [0006](0006-factory-feet-cradle-and-removable-top-retainer.md) | Sparks rest on their factory feet on a ventilated cradle, held by a removable top retainer with nominal play | Accepted (retrospective) |
| [0007](0007-digital-prototype-stance-and-staged-physical-validation.md) | Released as an explicitly unrated digital prototype, with a staged physical validation protocol | Accepted (retrospective) |
| [0008](0008-independent-audit-and-slicer-verification.md) | Independent geometry reconstruction and real slicer runs as a separate verification layer | Accepted (retrospective) |
| [0009](0009-release-artefact-set-and-integrity-manifest.md) | Release artefact set: canonical STLs, placement-only 3MF, no G-code, previews and viewer, plus a SHA-256 manifest | Accepted (retrospective) |
| [0010](0010-user-selected-wall-anchors-with-actual-size-template.md) | Wall attachment: fixed hole pattern through 16 mm flanges, anchors chosen by the installer | Accepted (retrospective) |
| [0011](0011-public-apache-2-single-commit-release.md) | Published as a public Apache-2.0 single-commit release (Revision 1) | Accepted (retrospective) |
