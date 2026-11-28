<!-- eo-models-contribution:viirs-weak-labeling -->

## Background and motivation

Weak fire observations can support EO training datasets only when matching uncertainty, native footprint and split leakage are documented.

## Objective

Deliver an independently executable VIIRS-to-higher-resolution-imagery preparation pipeline with explicit unknown/uncertain labels and reproducible dataset metadata. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `datasets/wildfire/viirs-weak-labeling/`.
Expected files (an equivalent local package layout is permitted with documentation):

```text
acquire.py
prepare.py
validate.py
dataset.py
config.yaml
metadata.yaml
requirements.txt
README.md
examples/
tests/
ci.json
```

## Technical requirements

1. Load or optionally retrieve versioned public VIIRS hotspot observations and suitable independent optical imagery; retain source IDs, timestamps, sensors, confidence/quality and provenance.
2. Implement configurable spatial and temporal association with explicit CRS, units, footprint uncertainty and native resolution differences using established third-party libraries.
3. Generate weak image-level classification labels and/or pixel supervision with explicit uncertain/unknown/ignored states; no hotspot point is an exact high-resolution fire perimeter.
4. Prevent missing observations, clouds and non-overpasses from becoming trusted negative labels; expose thresholds and ambiguity policies in config.
5. Implement geographically and temporally separated train/validation/test manifests with event-group isolation and deterministic split rules.
6. Produce standard files such as GeoTIFF/NPZ/GeoJSON/CSV and validated DatasetMetadata containing source/license, bands/resolution, date/geographic coverage, label/split methodology, limitations and citations.
7. Report sample counts, class/unknown distribution, matching lags/distances and quality exclusions; document how to audit/reproduce generated labels.
8. Deliver acquire/prepare/validate/dataset APIs/commands, own requirements/config, metadata, examples and mock-based tests; no other LeoTrek repository is required.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

NASA FIRMS offers public VIIRS active-fire archive observations, with optional account/email access. Copernicus Sentinel imagery is a candidate optical source with published terms. Exact selected product licenses/citations and redistribution rights must be recorded before real data are redistributed; NASA access is not a CC license grant. Offline local files and mocked acquisition are the default development route.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Load or optionally retrieve versioned public VIIRS hotspot observations and suitable independent optical imagery; retain source IDs, timestamps, sensors, confidence/quality and provenance.
- [ ] Implement configurable spatial and temporal association with explicit CRS, units, footprint uncertainty and native resolution differences using established third-party libraries.
- [ ] Generate weak image-level classification labels and/or pixel supervision with explicit uncertain/unknown/ignored states; no hotspot point is an exact high-resolution fire perimeter.
- [ ] Prevent missing observations, clouds and non-overpasses from becoming trusted negative labels; expose thresholds and ambiguity policies in config.
- [ ] Implement geographically and temporally separated train/validation/test manifests with event-group isolation and deterministic split rules.
- [ ] Produce standard files such as GeoTIFF/NPZ/GeoJSON/CSV and validated DatasetMetadata containing source/license, bands/resolution, date/geographic coverage, label/split methodology, limitations and citations.
- [ ] Report sample counts, class/unknown distribution, matching lags/distances and quality exclusions; document how to audit/reproduce generated labels.
- [ ] Deliver acquire/prepare/validate/dataset APIs/commands, own requirements/config, metadata, examples and mock-based tests; no other LeoTrek repository is required.

## Testing requirements

Mock acquisition and generate synthetic optical grids/hotspot tables. Cover spatial/temporal tolerance boundaries, timezone conversion, CRS differences, duplicate points, clouds/nodata, no-overpass unknowns and deterministic leak-free event splits. No API keys, satellite downloads or model contributions in tests.

Tests must run independently in a fresh CPU environment after dependency installation. Include malformed/missing inputs, resource cleanup and serialization/metadata failures. No network connectivity, API credentials, external satellite data, CUDA or proprietary services may be required by standard automated tests. Mock external services; separate real evaluations and physical hardware checks with explicit markers and invocation instructions.

## Documentation requirements

Include exact clean-environment installation commands, separate training/inference installation where applicable, reproducible execution commands for every stage, a working synthetic example, configuration defaults/overrides, input/output formats and API/CLI documentation. Include evaluation methodology, provenance/licensing/citations, resource constraints, supported hardware/dependency versions and known limitations. Model contributions include a model card. Describe optional tests/evaluations that were not executed; never imply hardware validation from mocked tests.

## Expected deliverables

- Complete code and effective configuration confined primarily to the assigned directory.
- Local dependency manifests, local `ci.json`, deterministic synthetic fixtures and independent automated tests.
- Runnable synthetic example plus documented optional public-data/hardware evaluation commands.
- Validated model/dataset/benchmark records as applicable, real artifact SHA-256 digests and independently loadable exported artifacts where supported.
- Documented actual evaluation/resource results in `results/` where applicable, with unknown values absent/null; do not commit large weights or datasets.
- README/API documentation, relevant model card and independent code/data/weights license and citation records.

## Independence requirements

- **The contribution must not depend on another open GitHub issue.** All 15 roadmap contributions may be developed simultaneously.
- **The contribution must not depend on another LeoTrek repository**, including eo-toolkit, eo-workflows or proprietary components. No submodules or neighboring-contribution imports.
- **The contribution must be independently installable, executable and testable.** Include all its own implementation, config, dependencies, tests, docs and examples.
- **The contributor must primarily modify the assigned contribution directory.** No central CI registration or shared training-framework change is required.
- Model pipelines own their dataset preparation, preprocessing, training, evaluation and inference. Optimization/inference/benchmark pipelines bring existing public or locally generated models, never unfinished repository models.

## Out of scope

A universal acquisition platform, model training, hard high-resolution perimeters, proprietary catalog integration and depending on eo-toolkit.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [NASA FIRMS archive access](https://firms.modaps.eosdis.nasa.gov/download/)
- [VIIRS 375 m contextual active-fire algorithm](https://doi.org/10.1016/j.rse.2013.12.008)
- [Copernicus Data Space terms and data licenses](https://dataspace.copernicus.eu/terms-and-conditions)
- [Rasterio windowed reads and writes](https://rasterio.readthedocs.io/en/stable/topics/windowed-rw.html)
