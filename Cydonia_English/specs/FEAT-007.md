# FEAT-007 — Historical observation replay
Depends on: FEAT-006
## Requirements
Source product labels and exact UTC times where available for Viking 1976, MGS 1998, HiRISE 2007 and 2023 observations; use verified dates only. Fetch/cache JPL Horizons or SPICE ephemerides, observer coordinates and query provenance. Recreate local illumination and camera geometry only when metadata supports it. Provide full mean-sol playback and exact acquisition preset where possible; identify approximations and unknowns.
## Acceptance
- Historical dates/angles traceable to public metadata; cross-check solar elevation and azimuth with published values using consistent conventions.
- Azimuth wrap interpolation tested; night, horizon and replay deterministic.
- Distinguish UTC, local solar time and mean-sol interval; no invented precise observation times.
- Show original photo and synchronized model; label unvalidated camera pose rather than claiming exact registration.
