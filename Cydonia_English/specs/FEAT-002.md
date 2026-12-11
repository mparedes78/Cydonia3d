# FEAT-002 — Reproducible GDAL-independent terrain extraction
Status: implemented and numerically checked in v2.
## Problem
On Windows, invoking gdal_translate produced WinError 2 because the executable was unavailable on PATH.
## Requirements
- Parse the original attached PDS label and read the little-endian single-precision raster directly with NumPy.
- Historical product specifics: RECORD_BYTES=12056, ^IMAGE=2 (one-based record pointer), PC_REAL, 32 bits/sample, scale 1, offset 0. Do not assume these values for other products.
- Extract the exact FEAT-001 crop; reject invalid or unexpected dimensions. Preserve elevation values as float32 in terrain_2m.npy.
- Regenerate the standalone HTML and the terrain visualization; GeoTIFF creation is optional if GDAL is installed. Preserve pre-existing GeoTIFF when GDAL is unavailable.
## Acceptance and observed results
- Direct extraction tested with PATH=/nonexistent; no GDAL dependency for the core pipeline.
- All 2,175,000 crop values compared equal using numpy.array_equal against the GDAL extraction.
- Historical deliverable: Cydonia_Parche_v2.zip. Windows deployment instructions use Python with NumPy and Pillow; independent Windows retest is not recorded.
