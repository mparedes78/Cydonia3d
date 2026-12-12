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

## Implementation
Status: implemented; reference fixtures and source parity passed, GPU acceptance pending.
Each terrain layer independently selects shaded elevation, grayscale hillshade, pure elevation, slope, Laplacian curvature or contour rendering. HiRISE also supports registered orthophoto with fixed captured brightness. Shared relative color limits 0–400 m use independent source zeroes; not a shared vertical datum. Palette colors match the earlier Python palette stops, not its original normalization or soft-light blending. Slope uses centered native-grid gradients; curvature is the five-point elevation Laplacian (m^-1), not intrinsic Gaussian curvature. Derivative samples use nearest native pixel centers; unavailable neighbors render gray. Contours follow interpolated mesh height and are affected by mesh decimation. HRSC native-grid derivatives use 50 m sinusoidal coordinates; display geometry is projected.
Independent ray marching uses nearest source samples, 1 m occlusion tolerance, HiRISE 8/4/2 m selection or HRSC 50 m step. Rays terminate at crop edge, missing data, or above maximum relative relief. No cross-layer shadows. Missing terrain can cause false illumination. Night has no direct sunlight; ambient brightness is display-only. Ray stepping is approximate and finer steps increase GPU cost.
## Verification
Python analytic plane, paraboloid, flat-shadow and broad-ridge fixtures passed. Embedded original elevation, registration payload and ephemeris are byte-identical to FEAT-005; JS syntax passed. Reference fixtures are not GPU execution or real-terrain convergence validation. Actual GLSL compilation, rendered numeric agreement, real-terrain convergence, and Windows GPU performance remain pending.
