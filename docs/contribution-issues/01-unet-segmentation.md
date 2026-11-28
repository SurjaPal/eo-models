<!-- eo-models-contribution:unet-segmentation -->

## Background and motivation

Pixel-level active-fire maps enable spatial wildfire analysis, while complete reproducible baselines let researchers assess sensor and compute tradeoffs.

## Objective

Deliver a standalone multispectral U-Net pipeline from dataset preparation through trained patch inference and portable export. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/unet-segmentation/`.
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

1. Select/version a public active-fire segmentation dataset; include source URL, license/citation and a complete local adapter. Do not require a dataset contribution from this repository.
2. Accept documented float32 CHW/NCHW multispectral patches with explicit ordered bands, normalization, nodata/valid masks and preserved geospatial metadata.
3. Implement configurable U-Net encoder/decoder, input channels and binary or multiclass logits; synchronize image/mask transforms without corrupting class IDs.
4. Implement seeded training and validation, checkpoints/resume, configurable BCE/cross-entropy and Dice loss or a justified combination, and geographic/event-level split isolation.
5. Evaluate valid-pixel precision, recall, F1, IoU and Dice with explicit thresholds, averaging and zero-denominator policy on a held-out real split.
6. Predict one image patch independently of training; document probability/mask output shapes, class definitions and nodata encoding.
7. Export ONNX where supported, report unsupported operators if any, and compare CPU exported predictions against the original model using declared absolute/relative tolerances.
8. Provide a model card, independently installable training/inference manifests, complete configuration and validated metadata with actual artifact hashes.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Sen2Fire is publicly downloadable with a CC-BY-4.0 record. Its reference masks originate in coarser MODIS fire products; resampling does not establish high-resolution perimeter truth. Independently document band mapping, weak-label implications and area-based splits, or justify another appropriately licensed dataset.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Select/version a public active-fire segmentation dataset; include source URL, license/citation and a complete local adapter. Do not require a dataset contribution from this repository.
- [ ] Accept documented float32 CHW/NCHW multispectral patches with explicit ordered bands, normalization, nodata/valid masks and preserved geospatial metadata.
- [ ] Implement configurable U-Net encoder/decoder, input channels and binary or multiclass logits; synchronize image/mask transforms without corrupting class IDs.
- [ ] Implement seeded training and validation, checkpoints/resume, configurable BCE/cross-entropy and Dice loss or a justified combination, and geographic/event-level split isolation.
- [ ] Evaluate valid-pixel precision, recall, F1, IoU and Dice with explicit thresholds, averaging and zero-denominator policy on a held-out real split.
- [ ] Predict one image patch independently of training; document probability/mask output shapes, class definitions and nodata encoding.
- [ ] Export ONNX where supported, report unsupported operators if any, and compare CPU exported predictions against the original model using declared absolute/relative tolerances.
- [ ] Provide a model card, independently installable training/inference manifests, complete configuration and validated metadata with actual artifact hashes.

## Testing requirements

Train/evaluate/predict/export a reduced U-Net on tiny generated multispectral masks. Cover odd sizes/padding, absent fire, ignored labels, all-nodata samples, malformed channel order/config, checkpoint reload and ONNX parity. Never download pretrained weights in standard tests.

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

Other architectures, large-raster tiling frameworks, public dataset generation services, fusion, forecasting and production emergency response.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Sen2Fire dataset record (CC-BY-4.0)](https://zenodo.org/records/10881058)
- [U-Net paper](https://arxiv.org/abs/1505.04597)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
