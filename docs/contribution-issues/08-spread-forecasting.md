<!-- eo-models-contribution:spread-forecasting -->

## Background and motivation

A reproducible temporal baseline enables research on spread prediction and uncertainty without implying operational readiness for emergency response.

## Objective

Deliver an independently executable research baseline with explicit horizons, temporal preparation, training, evaluation and spread probability inference. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/spread-forecasting/`.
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

1. Version a public temporal wildfire dataset, document licensing/citations, acquisition dates, history length, observation cadence and native resolution.
2. Implement temporal sequences and leakage-resistant event/geographic/time splits; no future observations, target-derived normalization or test-region leakage is permitted.
3. Incorporate historical fire maps and optionally weather/vegetation/terrain with explicit feature units, availability at forecast issue time, missing values and angular encoding.
4. Implement an appropriate configurable temporal forecasting architecture, seeded training/validation/checkpoints and independent evaluation/inference.
5. Define at least one explicit forecast horizon and a configurable horizon set where labels support it; produce georeferenced or grid-referenced per-horizon spread probabilities.
6. Compare against simple persistence/no-spread baselines for every supported horizon using AP/PR and IoU/F1 or justified spatial/probabilistic metrics with calibration/uncertainty discussion.
7. Document label noise, temporal aggregation, weather uncertainty and geographic generalization; state that the baseline is not operationally validated emergency response software.
8. Include complete configuration, isolated train/infer requirements, metadata with temporal layouts/horizon semantics, model card, resource report and synthetic temporal end-to-end example.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

WildfireSpreadTS is publicly downloadable from Zenodo under CC-BY-4.0. Its original experiment code is MIT. Inspect product/feature definitions and correction notices; independently implement the local adapter and preprocessing, without importing another contribution. No real-data download belongs in standard tests.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Version a public temporal wildfire dataset, document licensing/citations, acquisition dates, history length, observation cadence and native resolution.
- [ ] Implement temporal sequences and leakage-resistant event/geographic/time splits; no future observations, target-derived normalization or test-region leakage is permitted.
- [ ] Incorporate historical fire maps and optionally weather/vegetation/terrain with explicit feature units, availability at forecast issue time, missing values and angular encoding.
- [ ] Implement an appropriate configurable temporal forecasting architecture, seeded training/validation/checkpoints and independent evaluation/inference.
- [ ] Define at least one explicit forecast horizon and a configurable horizon set where labels support it; produce georeferenced or grid-referenced per-horizon spread probabilities.
- [ ] Compare against simple persistence/no-spread baselines for every supported horizon using AP/PR and IoU/F1 or justified spatial/probabilistic metrics with calibration/uncertainty discussion.
- [ ] Document label noise, temporal aggregation, weather uncertainty and geographic generalization; state that the baseline is not operationally validated emergency response software.
- [ ] Include complete configuration, isolated train/infer requirements, metadata with temporal layouts/horizon semantics, model card, resource report and synthetic temporal end-to-end example.

## Testing requirements

Generate short sequences with known moving fronts, irregular/missing timestamps and static/dynamic covariates. Assert no future leakage, sequence boundaries, independent event splits, explicit horizon alignment and probability ranges. Train/evaluate/infer on CPU with deterministic seeds; checkpoint/export parity where supported.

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

Operational spread dispatch, satellite scheduling, weather forecasting services, other model/dataset dependencies and claiming validated emergency response behavior.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [WildfireSpreadTS dataset record (CC-BY-4.0)](https://zenodo.org/records/8006177)
- [WildfireSpreadTS original implementation (MIT code)](https://github.com/SebastianGer/WildfireSpreadTS)
