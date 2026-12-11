# FEAT-006 — Scientific rendering and synchronized light
Depends on: FEAT-005
## Requirements
Implement pure elevation palette, shaded elevation, gray hillshade, slope, curvature, contours and registered photograph. Shared solar vector from v3. Reproduce existing Python altimetry palette and documented hillshade; expose neutral defaults and mark experimental settings. Separate per-source shadow computations, no shadows between exploded layers. Document sampling, tolerance, interpolation and boundary artifacts.
## Acceptance
- Same elevation maps to same palette under shared limits; display scale and legend visible.
- Quantitative modes match independent NumPy/GDAL fixture calculations within documented tolerances.
- Render modes switch without mutating source arrays.
- Shadow test on analytic flat and ridge fixtures passes; convergence test compares 8/4/2 m step.
- Full solar playback advances all visible layers together; night has no direct solar light.
