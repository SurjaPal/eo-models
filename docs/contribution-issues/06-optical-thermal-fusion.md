<!-- eo-models-contribution:optical-thermal-fusion -->

## Background and motivation

Complementary optical and thermal information may reduce ambiguity, but temporal offsets, resolutions and modality-specific errors require independent evaluation.

## Objective

Deliver a complete standalone optical/thermal detector including observation preparation, alignment, fusion training, evaluation, inference and unimodal baselines. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/optical-thermal-fusion/`.
Expected files (an equivalent local package layout is permitted with documentation):

```text
model.py
dataset.py
transforms.py
train.py
evaluate.py
predict.py
export.py
config.yaml
metadata.yaml
requirements-train.txt
requirements-inference.txt
model-card.md
README.md
examples/
tests/
results/
ci.json
```

## Technical requirements

1. Select/version compatible public optical and thermal products and suitable wildfire references; record code/data/weight licenses, sensor bands, timestamps, grids and calibration units.
2. Implement both independent local/acquisition preparation adapters using established libraries such as Rasterio/GDAL; no eo-toolkit or another model adapter is allowed.
3. Implement configurable spatial reprojection/resampling and temporal matching, documenting reference grid, interpolation, offsets, tolerances and coarse thermal footprint uncertainty.
4. Implement a justified fusion architecture and configurable seeded training/validation/checkpointing using leakage-resistant geographic/event/temporal splits.
5. Provide inference outputs with documented classification/segmentation/hotspot semantics, confidence, geospatial metadata and explicit missing-modality/nodata policy.
6. Train/evaluate optical-only and thermal-only baselines inside this directory under the same splits and compare with fusion; do not consume separate model issues.
7. Evaluate precision/recall/F1 and appropriate spatial metrics, and measure model size, latency and memory; separate scientific conclusions from synthetic checks.
8. Supply configuration, training/inference manifests, metadata, model card, optional portable export with parity when supported and a complete synthetic multisensor example.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Copernicus Sentinel data and NASA VIIRS thermal products are public candidate sources. Copernicus publishes terms and NASA publishes VNP02IMG/FIRMS product access information. An aligned optical/thermal wildfire benchmark with compatible licenses has not been verified here: choosing paired products/labels, verifying each product’s rights and documenting temporal/spatial compatibility are part of this contribution. Never reinterpret Sentinel-2 SWIR or Sentinel-5P aerosol as thermal IR.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Select/version compatible public optical and thermal products and suitable wildfire references; record code/data/weight licenses, sensor bands, timestamps, grids and calibration units.
- [ ] Implement both independent local/acquisition preparation adapters using established libraries such as Rasterio/GDAL; no eo-toolkit or another model adapter is allowed.
- [ ] Implement configurable spatial reprojection/resampling and temporal matching, documenting reference grid, interpolation, offsets, tolerances and coarse thermal footprint uncertainty.
- [ ] Implement a justified fusion architecture and configurable seeded training/validation/checkpointing using leakage-resistant geographic/event/temporal splits.
- [ ] Provide inference outputs with documented classification/segmentation/hotspot semantics, confidence, geospatial metadata and explicit missing-modality/nodata policy.
- [ ] Train/evaluate optical-only and thermal-only baselines inside this directory under the same splits and compare with fusion; do not consume separate model issues.
- [ ] Evaluate precision/recall/F1 and appropriate spatial metrics, and measure model size, latency and memory; separate scientific conclusions from synthetic checks.
- [ ] Supply configuration, training/inference manifests, metadata, model card, optional portable export with parity when supported and a complete synthetic multisensor example.

## Testing requirements

Create synthetic mismatched-resolution rasters with known CRS transforms/times. Check alignment, matching thresholds, missing modality, cloud/nodata, registration offsets, train/evaluate/infer and unimodal ablations. Mock remote calls; real acquisition/accuracy is optional and documented.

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

Shared multisensor platform, other model dependencies, scheduling, proprietary fusion services and claiming resampling creates new thermal spatial information.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Copernicus Data Space terms and data licenses](https://dataspace.copernicus.eu/terms-and-conditions)
- [NASA VIIRS VNP02IMG product description](https://ladsweb.modaps.eosdis.nasa.gov/missions-and-measurements/products/VNP02IMG/)
- [NASA FIRMS archive access](https://firms.modaps.eosdis.nasa.gov/download/)
- [Rasterio windowed reads and writes](https://rasterio.readthedocs.io/en/stable/topics/windowed-rw.html)
