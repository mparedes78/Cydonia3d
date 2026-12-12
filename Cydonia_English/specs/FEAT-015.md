# FEAT-015 — Additional Terrain Sources
Status: Planned
Depends on: FEAT-005, FEAT-012

## Requirements
Discover CTX stereo DTMs (typically 20 m), MOLA global grid and individual laser tracks, and additional HiRISE stereo pairs. Record product IDs, coverage, checksum, horizontal and vertical reference systems.

## Acceptance criteria
Verify actual coverage before import; validate native values and masks; CTX and MOLA coverage at target remains unconfirmed. Never equate interpolated spacing with measured resolution.

## Scientific constraints
Preserve original source products and provenance. Clearly distinguish measured terrain, derived geometry, display transformations and experimental estimates. No generative reconstruction or inference of artificial origin from visual resemblance alone.
