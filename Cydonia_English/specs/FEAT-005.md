# FEAT-005 — Geospatial ingestion and registration
Depends on: FEAT-004
## Requirements
Import HiRISE DTM, HRSC H3253_0000_DT4, and orthorectified HiRISE ESP_080970_2210. Support PDS3 and GeoTIFF via explicit adapters. Record product metadata and checksums. Reproject horizontal coordinates to a common Mars local metric frame, retaining native grids. Validate pixel center conventions and nodata. Review vertical datums separately; retain independent relative height displays if compatibility remains unknown. Optionally use GDAL for reprojection; no change to standalone playback.
## Acceptance
- Native values remain bitwise identical; metadata and transforms are reproducible.
- Known landmarks and common coverage align within a documented measured tolerance; rejected or missing regions remain masked.
- Photograph is a labeled image layer, never a DTM; texture draping uses verified registration.
- HRSC 50 m resolution remains explicitly distinguished from HiRISE 2 m; interpolated values never presented as new observations.
- Layer manager operates on all registered sources; no elevation difference until datum validation passes.

## Implementation and acceptance status
Implemented metadata-based registration for the supplied three products. HRSC is rendered on its native 50 m pixel centers projected into the HiRISE equirectangular frame, without elevation interpolation or extrapolation. Invalid/outside vertices are masked. Independent relative elevation zeroes are retained. Image is a registered texture with fixed captured lighting, not relit; HRSC uses local slope illumination only, not HiRISE cast shadows. The original HiRISE simulation is unchanged. The GDAL adapter reads PDS and GeoTIFF but the included recipe is product-specific, not a general-purpose ingestion UI.
Numerical projection round trip: 1.23e-9 m (arithmetic consistency, not physical registration accuracy). Orthophoto pixel-grid offset: one pixel in both axes, residual below 1e-6 m from metadata. HRSC valid native samples: 3474, range -12246 to -11860 m, independently referenced. Independent landmark matching, cross-datum validation, general ingestion UI and browser acceptance remain open. No quantitative elevation differences are enabled.
