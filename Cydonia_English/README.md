# Cydonia Explorer — English project baseline
Owner: Maximiliano Roberto Paredes  
Baseline: Solar v3, retrospectively specified; English localization of v3 included.
Project language: English for UI, simulations, specifications, source code, comments, tests, release notes, documentation and scientific report. Spanish is permitted for informal collaboration only.

## Feature register
| Feature | Scope | Status |
|---|---|---|
| FEAT-001 | Source imagery, terrain analysis and 3D explorer | Implemented historically |
| FEAT-002 | GDAL-independent reproducible DTM extraction | Implemented; exact array parity checked |
| FEAT-003 | Ephemeris-driven solar simulation and terrain shadows | Implemented; original UI user-confirmed |
| FEAT-004 | Layer manager and exploded view | Implemented; owner accepted |
| FEAT-005 | Geospatial ingestion and registration | Implemented for supplied products; validation pending |
| FEAT-006 | Scientific render modes and synchronized lighting | Planned |
| FEAT-007 | Historical astronomical observation replay | Planned |
| FEAT-008 | Quantitative terrain and morphology comparison | Planned |
| FEAT-009 | Scientific exports, provenance and independent reproduction | Planned |
| FEAT-010 | Validation and technical report | Planned |

Read SCIENTIFIC_RULES.md, SOURCE_MANIFEST.md, and VALIDATION.md before implementation. The English solar baseline is in baseline/solar; open visor_solar.html offline in a WebGL 2 browser. The previous release archives remain unchanged.
Implement one feature at a time. Each requires a specification, implementation, automated checks, reproducible fixtures, release notes, manual acceptance and regression assessment. Never change measured geometry to accentuate resemblance.
