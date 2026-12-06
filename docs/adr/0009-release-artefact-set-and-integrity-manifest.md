# ADR-0009: Release artefact set: canonical STLs, placement-only 3MF, no G-code, previews and viewer, plus a SHA-256 manifest

## Status

Accepted (retrospective, inferred 2026-12-06)

## Context

Builders use different printers and filament, and the files must be checkable against the audited versions.

## Decision

`print/` ships the STLs as canonical plus two optional Bambu 3MF plates for placement only (README warns they carry stock 2-wall/15% settings, not the audited profile). G-code is deliberately not supplied, and `.gitignore` excludes `*.gcode`. `docs/` carries PNG previews, an actual-size A4 wall-hole template PDF, a combined GLB and a single-file interactive HTML viewer. `SHA256SUMS.txt` lists hashes for every other tracked file at release (31 entries, all verify at 9ae14f0). `.gitattributes` marks binaries, `docs/*.html and docs/*.json` as linguist-generated and meshes as vendored.

## Consequences

### Positive

- Users slice for their own machine; hashes let them confirm they print the audited meshes.

### Negative

- The HTML viewer loads libraries and fonts from public CDNs at view time (jsdelivr, unpkg, esm.sh, cdnjs, Google and Bunny fonts), so it needs network access and trusts those hosts (A-008).
- Any new file, including these ADR docs, is not in `SHA256SUMS.txt` until the manifest is regenerated (A-009).

## Alternatives considered

Shipping printer-ready G-code (rejected: "No G-code is supplied. Slice with your own printer and filament settings.").

## Evidence

- print/README.md
- README.md "What to print", "Validation and regeneration"
- SHA256SUMS.txt (`shasum -a 256 -c` all OK on 2026-12-06)
- .gitattributes
- .gitignore
- docs/twin-spark-wall-mount.html (external hosts only inspected)
