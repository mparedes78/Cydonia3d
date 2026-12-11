# FEAT-003 — Ephemeris-driven solar cycle and terrain shadows
Status: implemented in Solar v3; original browser interaction confirmed by owner.
## Requirements
- Scientific mode uses NASA/JPL Horizons apparent unrefracted solar azimuth and elevation for an observer on Mars; preserve the full response and request.
- Observer: 350.54° east, 40.75° planetocentric north; convert to geodetic using atan(tan(latitude)*(a/b)^2), a=3396.19 km, b=3376.2 km. Result about 41.084809° north; ellipsoid altitude 0 km. The response confirms 9.46° west.
- 297 samples, UTC 2023-11-04 00:00 through 2023-11-05 00:40, 300 s step. Play 88775 s (approximately one mean sol, not local midnight-to-midnight). Linear elevation and shortest-arc azimuth interpolation. A uniform sun direction applies across the crop.
- In east/up/south coordinates the solar unit vector is (sin(A)cos(E), sin(E), -cos(A)cos(E)), azimuth clockwise from north.
- Compute nonnegative normal-dot-sun direct illumination; no direct light below horizon. Terrain ray marching towards sun at 8 m steps with 1 m vertical tolerance, up to 540 samples or crop exit; nearest-neighbor DTM lookup. Ambient light is display-only.
- Provide play, pause, time slider, manual experimental mode, shadow toggle, orbit/flight, mesh resolution, palette/grayscale and PNG export. Manual mode is explicitly labeled, not presented as dated astronomy.
## Validation and limitations
Source elevation range approximately -34.2513° to 63.662597°. The owner observed that apparent facial resemblance varies with azimuth; this is qualitative and does not establish origin. No atmospheric scattering, penumbra, radiometric calibration or external terrain. No exact historical image comparison, independent shadow reference, or automated GPU visual acceptance yet. Grid orientation relative to true north must be verified for high-precision replay. Observer ellipsoid height and fixed location are approximations.
Historical deliverable: Cydonia_Solar_v3.zip.
