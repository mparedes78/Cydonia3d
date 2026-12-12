# FEAT-012 — Multi-Region Exploration
Status: Planned
Depends on: FEAT-005

## Requirements
Load region manifests, coordinate frames, coverage masks and local terrain meshes; support switching regions without changing native elevation arrays.

## Acceptance criteria
Two independently sourced regions load with correct units, location and provenance; missing coverage is masked.

## Scientific constraints
Preserve original source products and provenance. Clearly distinguish measured terrain, derived geometry, display transformations and experimental estimates. No generative reconstruction or inference of artificial origin from visual resemblance alone.
