# FEAT-008 — Quantitative terrain comparison
Depends on: FEAT-005, FEAT-006, FEAT-007
## Requirements
Profiles, slope/curvature, relief, distance and bilateral symmetry with user-defined axis. Compute differences only after compatible vertical datum and registration verification; compare common support at appropriate resolution, mask nodata and report uncertainty. Include nearby comparable mesas as controls, sensitivity to axis and lighting, and predefined metrics.
## Acceptance
- Known synthetic fixtures recover expected distances, slopes, differences and symmetry.
- Quantitative results invariant to layer offsets, palette and opacity.
- Residuals include units, native/resampled spacing, datum, masks and registration error.
- If datum unresolved, difference function unavailable with explanation.
- No inference of artificial origin based solely on face likeness.
