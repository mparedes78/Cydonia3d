# Validation ledger
| Check | Evidence/status |
|---|---|
| Source bytes | SHA-256 computed locally; manifest records them |
| DTM extraction | Exact equality with GDAL crop checked historically |
| No-GDAL execution | Historically checked using empty executable PATH |
| Solar data | 297 samples, finite terrain, observer coordinates asserted by generator |
| English solar baseline | Rebuild and exact embedded terrain, ephemeris and shader parity; translated UI strings |
| Original v3 visual interaction | Owner reported functioning solar controls and changing resemblance |
| English browser/GPU test | Pending manual acceptance; not claimed as performed |
| Independent terrain shadow benchmark | Pending |
| Historical observation reprojection and photometric comparison | Pending |
| Cross-source vertical datum compatibility and registration | Pending |
| Artificial-origin hypothesis | Not established; no inference from resemblance alone |

Preserve all historical releases unchanged. English localization is a derivative, not a change to the physical model. Static research outputs are historical evidence and may retain Spanish annotations; future outputs must be English.

## FEAT-004
Passed: exact embedded terrain and ephemeris parity, shader equivalence apart from visual offset/opacity, shared geometry allocation and JavaScript syntax. The browser smoke test could not launch because the Chromium executable is missing in the execution environment. Browser rendering, controls, screenshot downloads and Windows GPU performance remain pending. The test script is included for independent execution.

## FEAT-005
Passed native sample and photo grid checks, projection round trip, HiRISE baseline parity and JS syntax. No independent landmark accuracy or browser GPU validation performed. FEAT-004 and its daylight startup were accepted by the owner.

## FEAT-006
Source parity, analytic numerical reference fixtures and JavaScript syntax passed. Browser GPU execution is not verified; no claim of measured GPU numerical accuracy or actual terrain ray-step convergence. Reference fixtures span 8/4/2/50 m steps for a broad ridge and flat terrain.
