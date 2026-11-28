<!-- eo-models-contribution:segformer-segmentation -->

## Background and motivation

Transformer segmentation offers an alternative accuracy/resource tradeoff that should be reproducibly measured for EO sensors and constrained inference.

## Objective

Deliver an independently executable multispectral SegFormer training/evaluation/inference pipeline and resource suitability report. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/segformer-segmentation/`.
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

1. Select a SegFormer variant (a small B0 baseline is suitable) and document architecture, parameter count, expected memory and input-size behavior.
2. Implement independent public dataset preparation, event/geographic splits, channel mapping, nodata-aware transforms and training-only normalization.
3. Adapt patch embedding/input channels for required spectral bands; document initialization and any external implementation/pretrained-weight licenses.
4. Implement reproducible configurable training/validation/checkpoints and pixel-level inference with explicit resize/interpolation/class/nodata semantics.
5. Evaluate held-out precision, recall, F1, IoU and Dice using valid pixels and declare threshold and class averaging.
6. Measure model size, CPU latency and process memory; report any FLOP estimates separately from measured latency and discuss edge/space suitability without claiming flight qualification.
7. Export ONNX where supported and validate CPU predictions against native inference with explicit tolerances or reproducible documented limitations.
8. Deliver complete config, isolated dependency manifests, synthetic tests/examples, model metadata and a model card.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Use a justified public active-fire segmentation dataset. Sen2Fire’s record declares CC-BY-4.0; its labels are not exact high-resolution perimeters. Independently implement preparation and provenance, without relying on another dataset/model issue.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Select a SegFormer variant (a small B0 baseline is suitable) and document architecture, parameter count, expected memory and input-size behavior.
- [ ] Implement independent public dataset preparation, event/geographic splits, channel mapping, nodata-aware transforms and training-only normalization.
- [ ] Adapt patch embedding/input channels for required spectral bands; document initialization and any external implementation/pretrained-weight licenses.
- [ ] Implement reproducible configurable training/validation/checkpoints and pixel-level inference with explicit resize/interpolation/class/nodata semantics.
- [ ] Evaluate held-out precision, recall, F1, IoU and Dice using valid pixels and declare threshold and class averaging.
- [ ] Measure model size, CPU latency and process memory; report any FLOP estimates separately from measured latency and discuss edge/space suitability without claiming flight qualification.
- [ ] Export ONNX where supported and validate CPU predictions against native inference with explicit tolerances or reproducible documented limitations.
- [ ] Deliver complete config, isolated dependency manifests, synthetic tests/examples, model metadata and a model card.

## Testing requirements

Construct a tiny random-initialized variant for offline CPU train/evaluate/predict tests. Cover multispectral patch embedding, non-square inputs/resizing, ignored classes/nodata, checkpoint reload and supported ONNX export parity. No Hugging Face downloads during standard tests.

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

A mandatory shared Transformer framework, other architectures, foundation-model pretraining and emergency-response deployment.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Sen2Fire dataset record (CC-BY-4.0)](https://zenodo.org/records/10881058)
- [SegFormer paper](https://arxiv.org/abs/2105.15203)
- [Transformers SegFormer documentation](https://huggingface.co/docs/transformers/model_doc/segformer)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
