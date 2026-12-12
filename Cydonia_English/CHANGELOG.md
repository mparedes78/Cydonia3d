# Changelog
## FEAT-004 — Layer Manager and Exploded View
- Added a standalone English layer explorer; original solar v3 files unchanged.
- Two renderings of one measured HiRISE dataset share geometry, illumination and camera.
- Added per-layer visibility, opacity, display offset and order, global separation, exploded toggle, and layer reset.
- PNG export requests a separate JSON metadata download; allow multiple downloads if the browser prompts.
- Static scientific parity passed; actual WebGL browser validation pending.

### FEAT-004.1 — Daylight initial view
- Start at the highest sampled solar elevation (2023-11-04 08:55 UTC, 63.662597 degrees).
- The full-sol playback still starts at the original UTC interval boundary. No changes to ephemerides or terrain.
- Owner confirmed FEAT-004 renders in Windows; this startup adjustment awaits confirmation.

## FEAT-005 — Geospatial Registration
- Native HRSC mesh, registered HiRISE orthophoto, product metadata and reproducible registration recipe.
- Independent height baselines; no datum conversion or difference measurement.
- Preserved original layer explorer and daylight startup.

## Roadmap expansion — FEAT-011 through FEAT-019
- Added research specifications for illumination, new regions, controls, additional data, stereo reconstruction, meshes, feature tracing and multi-resolution validation. Documentation only; no simulator changes.

## FEAT-006 — Scientific Rendering Modes
- Per-layer scientific rendering modes, fixed relative elevation palette, slope, Laplacian and contours.
- Source-specific approximate cast shadows, configurable HiRISE ray steps, export settings.
- Original source data and ephemerides unchanged; reference numerical tests passed; GPU acceptance pending.
