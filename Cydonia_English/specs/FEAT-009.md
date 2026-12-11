# FEAT-009 — Reproducible scientific export
Depends on: FEAT-008
## Requirements
Export PNG with provenance, numeric CSV profiles/metrics, original or registered GeoTIFF where supported, and OBJ/GLB with declared coordinate units and vertical reference. Export project manifest with product IDs, checksums, transforms, ephemerides, rendering parameters, source citations and software versions. Provide exact reproduction commands and offline fixtures.
## Acceptance
- Import exported manifest restores layer configuration and timestamps.
- Independent tool reads exported geometry/rasters with matching coordinates and values within declared precision.
- Display offsets never silently enter scientific geometry export; explicit visual-scene export labeled separately.
- Fresh installation regenerates artifacts from verified public source data.
