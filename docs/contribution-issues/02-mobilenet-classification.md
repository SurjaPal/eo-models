<!-- eo-models-contribution:mobilenet-classification -->

## Background and motivation

Image-level wildfire screening can reduce downstream processing on constrained devices when probabilities, false alarms and runtime costs are reported honestly.

## Objective

Deliver a complete lightweight MobileNetV3 satellite patch classifier with independent training, evaluation, inference and export. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/mobilenet-classification/`.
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

1. Own dataset acquisition/preparation and patch-level label derivation; record dataset version/license and geographically separated train/validation/test splits.
2. Adapt MobileNetV3-Small or Large input convolutions to the declared spectral channels and document random initialization or separately licensed pretrained weights.
3. Implement seeded configurable training, validation, checkpointing, class imbalance handling and preprocessing fitted only on training data.
4. Expose inference-only image-level class-1 wildfire presence probabilities with explicit threshold and class order; do not advertise segmentation masks.
5. Evaluate precision, recall, F1 and false-positive rate with denominator/confusion counts and a documented held-out threshold selection protocol.
6. Measure serialized model size and CPU inference mean/median/P95 latency under documented batch/thread/warmup settings; record the hardware and real artifact digest.
7. Export ONNX where supported and compare CPU predictions with original framework predictions within documented tolerances.
8. Provide separate training/inference requirements, independent synthetic example/tests, metadata, complete config and model card.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Sen2Fire (public, CC-BY-4.0) is a candidate source for independently derived image-level presence labels. Define how valid fire pixels become patch labels and avoid leakage; this is a derived classification task, not pixel segmentation. Verify suitability or select another licensed satellite dataset.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Own dataset acquisition/preparation and patch-level label derivation; record dataset version/license and geographically separated train/validation/test splits.
- [ ] Adapt MobileNetV3-Small or Large input convolutions to the declared spectral channels and document random initialization or separately licensed pretrained weights.
- [ ] Implement seeded configurable training, validation, checkpointing, class imbalance handling and preprocessing fitted only on training data.
- [ ] Expose inference-only image-level class-1 wildfire presence probabilities with explicit threshold and class order; do not advertise segmentation masks.
- [ ] Evaluate precision, recall, F1 and false-positive rate with denominator/confusion counts and a documented held-out threshold selection protocol.
- [ ] Measure serialized model size and CPU inference mean/median/P95 latency under documented batch/thread/warmup settings; record the hardware and real artifact digest.
- [ ] Export ONNX where supported and compare CPU predictions with original framework predictions within documented tolerances.
- [ ] Provide separate training/inference requirements, independent synthetic example/tests, metadata, complete config and model card.

## Testing requirements

Generate multichannel positive/negative patches locally; test channel adaptation, singleton/batched probabilities, imbalance/all-negative inputs, threshold behavior, deterministic checkpoint reload, CPU inference without training imports, export parity and empty/invalid data errors.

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

Pixel segmentation, shared MobileNet backbones consumed by another issue, centralized dataset infrastructure and operational wildfire alert delivery.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Sen2Fire dataset record (CC-BY-4.0)](https://zenodo.org/records/10881058)
- [Searching for MobileNetV3](https://arxiv.org/abs/1905.02244)
- [TorchVision MobileNetV3 builders](https://docs.pytorch.org/vision/stable/models/mobilenetv3.html)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
