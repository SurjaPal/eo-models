<!-- eo-models-contribution:knowledge-distillation -->

## Background and motivation

Teacher-student learning can transfer quality into smaller inference models, but must be compared with the same student trained without distillation.

## Objective

Deliver a standalone teacher/student training, distillation, evaluation and inference-size/latency comparison pipeline. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `optimization/knowledge-distillation/`.
Expected files (an equivalent local package layout is permitted with documentation):

```text
optimize.py
evaluate.py
benchmark.py
config.yaml
requirements.txt
README.md
examples/
tests/
results/
ci.json
```

## Technical requirements

1. Supply teacher and smaller student models, independent data preparation/transforms, labels, training/evaluation and inference code within the directory.
2. Implement configurable soft-target/ground-truth loss weighting and temperature; document temperature scaling (including any T-squared factor) and numerical stability.
3. Keep teacher parameters frozen/eval during distillation; handle logits/class ordering and any feature matching with explicit dimensional compatibility.
4. Train a baseline student without distillation under identical splits, seeds, optimizer/data budget and report both student results plus teacher quality.
5. Compare accuracy/task metrics and prediction calibration or justified quality metrics on held-out data; do not claim synthetic improvements establish wildfire skill.
6. Measure standalone student/teacher artifact size and CPU inference latency under recorded batch/thread/warmup conditions; inference cannot require teacher/training imports.
7. Export teacher/student artifacts where supported, real digests, validated model/benchmark metadata and effective training configurations.
8. Provide own requirements, train/optimize/evaluate/benchmark commands, reproducible examples, tests and limitations including teacher bias and additional training cost.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Generate independent original teacher/student architectures and synthetic examples locally with explicit licenses. Train the teacher within this contribution or provide deterministic reproducible parameters. Optional public teachers require separately verified code/weight/data licenses; no repository model is a prerequisite.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Supply teacher and smaller student models, independent data preparation/transforms, labels, training/evaluation and inference code within the directory.
- [ ] Implement configurable soft-target/ground-truth loss weighting and temperature; document temperature scaling (including any T-squared factor) and numerical stability.
- [ ] Keep teacher parameters frozen/eval during distillation; handle logits/class ordering and any feature matching with explicit dimensional compatibility.
- [ ] Train a baseline student without distillation under identical splits, seeds, optimizer/data budget and report both student results plus teacher quality.
- [ ] Compare accuracy/task metrics and prediction calibration or justified quality metrics on held-out data; do not claim synthetic improvements establish wildfire skill.
- [ ] Measure standalone student/teacher artifact size and CPU inference latency under recorded batch/thread/warmup conditions; inference cannot require teacher/training imports.
- [ ] Export teacher/student artifacts where supported, real digests, validated model/benchmark metadata and effective training configurations.
- [ ] Provide own requirements, train/optimize/evaluate/benchmark commands, reproducible examples, tests and limitations including teacher bias and additional training cost.

## Testing requirements

Generate tiny teacher/student datasets, run CPU teacher/student/distillation training, verify temperature/weight edge cases, zero teacher gradients, class mismatch failures, finite loss, reproducibility and inference reload without teacher. Report no assumed accuracy improvement when measurements do not show one.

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

Depending on another teacher/model/trainer issue, teacher model scraping, private weights, shared centralized training infrastructure and automatic model selection.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)
