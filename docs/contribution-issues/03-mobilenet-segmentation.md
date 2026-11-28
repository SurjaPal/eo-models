<!-- eo-models-contribution:mobilenet-segmentation -->

## Background and motivation

A lightweight segmentation decoder can provide spatial fire predictions under memory and latency constraints, but requires an independent complete evaluation.

## Objective

Deliver a multispectral MobileNetV3-backbone semantic segmentation pipeline with its own decoder, adapters, training and inference. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/mobilenet-segmentation/`.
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

1. Implement an independent public-dataset adapter and local preprocessing for multispectral imagery, masks, validity and geospatial provenance.
2. Adapt a MobileNetV3 backbone to the declared channels and implement a lightweight decoder such as LR-ASPP; keep architecture/code/weight licensing distinct.
3. Implement seeded configurable training/validation, loss functions, class imbalance handling, checkpoints and independent held-out evaluation.
4. Produce pixel-level probability/logit tensors and masks with documented class axis, spatial sizing, threshold and nodata semantics.
5. Report valid-pixel precision, recall, F1, IoU and Dice, class prevalence and split/leakage methodology.
6. Measure model artifact size, CPU latency and peak process memory with explicit sampling/scope, warmups, batches, threads and hardware.
7. Export ONNX where supported and validate numerical prediction/mask parity against the original implementation.
8. Include independent manifests, config, model/dataset metadata, synthetic example, automated tests and a model card.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Sen2Fire is available under the dataset record’s CC-BY-4.0 terms. Its MODIS-derived masks have coarse-label limitations. Select and justify bands, label treatment and spatially isolated splits; no classification contribution is required.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Implement an independent public-dataset adapter and local preprocessing for multispectral imagery, masks, validity and geospatial provenance.
- [ ] Adapt a MobileNetV3 backbone to the declared channels and implement a lightweight decoder such as LR-ASPP; keep architecture/code/weight licensing distinct.
- [ ] Implement seeded configurable training/validation, loss functions, class imbalance handling, checkpoints and independent held-out evaluation.
- [ ] Produce pixel-level probability/logit tensors and masks with documented class axis, spatial sizing, threshold and nodata semantics.
- [ ] Report valid-pixel precision, recall, F1, IoU and Dice, class prevalence and split/leakage methodology.
- [ ] Measure model artifact size, CPU latency and peak process memory with explicit sampling/scope, warmups, batches, threads and hardware.
- [ ] Export ONNX where supported and validate numerical prediction/mask parity against the original implementation.
- [ ] Include independent manifests, config, model/dataset metadata, synthetic example, automated tests and a model card.

## Testing requirements

Run a tiny CPU train/evaluate/predict cycle with generated masks and no weight downloads. Check decoder resolution, odd image sizes, nodata exclusion, empty foreground, export parity, reload determinism and CPU-only inference manifests.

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

Depending on or modifying the MobileNetV3 classification contribution; production raster streaming, other architectures and hardware-specific optimizers.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Sen2Fire dataset record (CC-BY-4.0)](https://zenodo.org/records/10881058)
- [Searching for MobileNetV3](https://arxiv.org/abs/1905.02244)
- [TorchVision MobileNetV3 builders](https://docs.pytorch.org/vision/stable/models/mobilenetv3.html)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
