# FEAT-004 — Layer manager and exploded 3D view
Status: Implemented; static validation passed; browser rendering confirmed by owner; startup daylight patch pending acceptance
Depends on: Solar v3 baseline
## Objective
Compare multiple renderings of the existing HiRISE DTM at the same horizontal coordinates while separating surfaces vertically.
## Scope
Add layer registry and rendering pipeline, initially using the same verified HiRISE grid in distinct layers (altimetry and monochrome). This is a UI/architecture milestone, not cross-source registration.
## Requirements
- Layer fields: stable ID, label, source ID, geometry reference, render mode, visibility, opacity 0–100%, display offset in metres, order.
- Shared camera, solar vector, time slider, play/pause and navigation.
- UI controls per layer: visibility, opacity, offset, reorder. Global exploded mode and separation in metres; reset to original offsets.
- Default two layers, with 0 m and 500 m visual offsets. Clearly identify same-source duplicates.
- Scientific coordinates/height buffers immutable. Offset only applied to rendering transform, never to shadows within an individual layer or exported measurements.
- Render opaque surfaces with depth test; translucent surfaces sorted back-to-front with documented limits. No cross-layer cast shadows.
- Preserve offline operation, no mandatory GDAL, and original v3 controls.
- Avoid duplicating large geometry buffers for identical sources; target responsive operation at default 4 m mesh.
## Acceptance tests
AC1: v3 data and source checksum unchanged.
AC2: two layers appear at matching horizontal coordinates; offset 500 m is 0.5 km in world units.
AC3: hiding either layer removes only that layer; opacity and reorder update display without changing source.
AC4: camera orbit/free flight and solar-day replay affect both layers synchronously.
AC5: changing visual offset leaves source height values, per-layer shading and shadow calculation unchanged.
AC6: reset restores defaults; toggling exploded mode returns collocated surfaces (document occlusion).
AC7: screenshot and metadata include layer identities, offsets, modes, solar timestamp and shadow settings.
AC8: code syntax, fixture tests and browser smoke test; Windows user validates performance and appearance.
## Out of scope
HRSC import, photograph registration, elevation differencing, historical dates, advanced photometry.
## Deliverable
Patch ZIP containing updated HTML/template, generator, README, tests and change log. Do not replace v3.
