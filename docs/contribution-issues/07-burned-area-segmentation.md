<!-- eo-models-contribution:burned-area-segmentation -->

## Background and motivation

Mapping previously burned land supports impact analysis and vegetation monitoring and must be distinguished from active-fire detection.

## Objective

Deliver an independent pre/post-fire change-detection or segmentation pipeline producing evaluated burned-area masks. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/burned-area-segmentation/`.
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

1. Implement independent dataset preparation for suitable pre-fire and post-fire multispectral observations; document licensing, timestamps, pairing and regional/event split isolation.
2. Preserve band order, reflectance normalization, geospatial grid/CRS and nodata masks; align paired observations with declared tolerances and interpolation.
3. Implement a justified change-detection or segmentation architecture and independent configurable seeded training, validation and checkpoints.
4. Predict burned-area probabilities and masks; clearly distinguish historical burn scars from active-fire probabilities and define missing-data values.
5. Write georeferenced masks where source geometry exists and document extent/grid consistency; support individual patch inference without another inference contribution.
6. Evaluate valid-pixel precision, recall, F1, IoU/Dice and spatial errors; disclose cloud coverage, temporal lag, label uncertainty and leakage risks.
7. Report model size and illustrative CPU latency/memory with actual methodology; portable export/parity where supported.
8. Provide complete local adapters/transforms/config, separated requirements, model/dataset metadata, synthetic examples/tests and a model card.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

The provider HLS Burn Scars card declares CC-BY-4.0 and multispectral scenes/masks, including missing-data labels. It does not establish that every sample includes a pre-fire paired image. Select/version suitable pre/post-fire observations independently, verify derived licenses and preserve pairing provenance rather than assuming those pairs are supplied.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Implement independent dataset preparation for suitable pre-fire and post-fire multispectral observations; document licensing, timestamps, pairing and regional/event split isolation.
- [ ] Preserve band order, reflectance normalization, geospatial grid/CRS and nodata masks; align paired observations with declared tolerances and interpolation.
- [ ] Implement a justified change-detection or segmentation architecture and independent configurable seeded training, validation and checkpoints.
- [ ] Predict burned-area probabilities and masks; clearly distinguish historical burn scars from active-fire probabilities and define missing-data values.
- [ ] Write georeferenced masks where source geometry exists and document extent/grid consistency; support individual patch inference without another inference contribution.
- [ ] Evaluate valid-pixel precision, recall, F1, IoU/Dice and spatial errors; disclose cloud coverage, temporal lag, label uncertainty and leakage risks.
- [ ] Report model size and illustrative CPU latency/memory with actual methodology; portable export/parity where supported.
- [ ] Provide complete local adapters/transforms/config, separated requirements, model/dataset metadata, synthetic examples/tests and a model card.

## Testing requirements

Generate pre/post multichannel arrays and small georeferenced fixtures with known changed areas, no-change regions, nodata/cloud masks and temporal offsets. Test alignment, spatial output metadata, train/evaluate/infer, reload and supported export parity.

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

Active-fire detection, consuming another U-Net implementation, broad recovery monitoring platforms and unvalidated high-resolution ground-truth claims.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [HLS Burn Scars provider card (CC-BY-4.0)](https://huggingface.co/datasets/ibm-nasa-geospatial/hls_burn_scars/blob/main/README.md)
- [Copernicus Data Space terms and data licenses](https://dataspace.copernicus.eu/terms-and-conditions)
- [Rasterio windowed reads and writes](https://rasterio.readthedocs.io/en/stable/topics/windowed-rw.html)
- [U-Net paper](https://arxiv.org/abs/1505.04597)
