<!-- eo-models-contribution:quantization -->

## Background and motivation

Precision reduction can reduce artifact and runtime costs, but benefits and accuracy loss depend on calibration, operators and execution hardware.

## Objective

Deliver a standalone FP32/FP16/INT8 quantization, validation and measurement toolkit using its own already available reference model. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `optimization/quantization/`.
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

1. Create or select an independently available reference model; include its generator/local fixture and unoptimized FP32 inference without importing another repository contribution.
2. Implement applicable FP16 conversion and INT8 post-training quantization with explicit static/dynamic strategy, operator coverage and representative calibration protocol.
3. Separate calibration from held-out accuracy evaluation, preserve input/band/layout semantics and save effective configuration/seeds/artifact hashes.
4. Validate native/optimized outputs, finite/probability constraints and numerical tolerances; report unsupported conversions/providers without silently falling back.
5. Compare original/optimized artifact bytes, measured latency and process/accelerator memory on the same documented device, input shape, batch and thread settings.
6. Measure task quality/accuracy degradation on a suitable dataset; synthetic agreement and real-world EO quality must be reported separately.
7. Document where FP16/INT8 kernels are available and that a smaller artifact need not be faster; CPU support is mandatory for supported baseline operations.
8. Export comparison records using BenchmarkMetadata, including methods/warmups/iterations/precision/digests, with unavailable energy metrics left null; deliver optimize/evaluate/benchmark commands, local manifests/config/tests/results/docs.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Generate a tiny original seeded model and calibration/evaluation data within this directory (prepared under the contribution’s code license). This is the required offline baseline and avoids external-weight licensing or unfinished-model dependencies. Optional public models need a pinned version, license, hash and redistribution review.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Create or select an independently available reference model; include its generator/local fixture and unoptimized FP32 inference without importing another repository contribution.
- [ ] Implement applicable FP16 conversion and INT8 post-training quantization with explicit static/dynamic strategy, operator coverage and representative calibration protocol.
- [ ] Separate calibration from held-out accuracy evaluation, preserve input/band/layout semantics and save effective configuration/seeds/artifact hashes.
- [ ] Validate native/optimized outputs, finite/probability constraints and numerical tolerances; report unsupported conversions/providers without silently falling back.
- [ ] Compare original/optimized artifact bytes, measured latency and process/accelerator memory on the same documented device, input shape, batch and thread settings.
- [ ] Measure task quality/accuracy degradation on a suitable dataset; synthetic agreement and real-world EO quality must be reported separately.
- [ ] Document where FP16/INT8 kernels are available and that a smaller artifact need not be faster; CPU support is mandatory for supported baseline operations.
- [ ] Export comparison records using BenchmarkMetadata, including methods/warmups/iterations/precision/digests, with unavailable energy metrics left null; deliver optimize/evaluate/benchmark commands, local manifests/config/tests/results/docs.

## Testing requirements

Run seeded small-model FP32 and INT8 paths offline on CPU; test representative calibration separation, artifact reload, output tolerances, unsupported FP16 providers, malformed inputs and metadata validation. Hardware-specific comparisons are opt-in and never required for tests.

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

Implementing a wildfire model, depending on another issue’s trained weights, training a common model library, Jetson-only engine infrastructure and universal speedup promises.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [ONNX Runtime quantization documentation](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
