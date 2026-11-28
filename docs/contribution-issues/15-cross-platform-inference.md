<!-- eo-models-contribution:cross-platform-inference -->

## Background and motivation

Comparable resource measurements across heterogeneous EO compute targets need a common record and transparent methodology, not guessed metrics or runtime-specific assumptions.

## Objective

Deliver a standalone benchmark suite for Raspberry Pi, Jetson, AMD64 CPUs and optional GPU workstations using independently available reference models. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `benchmarks/cross-platform-inference/`.
Expected files (an equivalent local package layout is permitted with documentation):

```text
benchmark.py
hardware.py
metrics.py
config.yaml
requirements.txt
README.md
examples/
tests/
results/
ci.json
```

## Technical requirements

1. Support at least CPU ONNX Runtime with explicit provider selection; GPU/vendor providers are optional adapters inside this directory with independently declared requirements.
2. Offer independent benchmark commands and configurable input shape/layout, concrete batch sizes, warmups, measured iterations and thread settings; validate model input compatibility.
3. Measure mean, median, P95 latency and throughput with documented synchronous timing and accelerator synchronization when relevant; distinguish inference-only from end-to-end boundaries.
4. Measure peak process RAM and CPU utilization using a documented sampler/scope; distinguish peak observation from allocation size and normalize CPU percentage explicitly.
5. Collect accelerator memory/utilization when supported, and power/energy only with suitable instrumentation/counters; retain unavailable metrics as null with explanation.
6. Capture hardware identifier, CPU architecture/model, accelerator, available memory, OS/backend versions, precision, thermal/power/clock state, artifact checksum and aware timestamp.
7. Export validated BenchmarkMetadata JSON records including units, energy source/boundaries/measured-or-estimated kind, repetitions and methodology; produce comparison tables without claiming incomparable runs are equivalent.
8. Document separate clean installations for Raspberry Pi/Jetson/AMD64/GPU hosts, no automatic drivers and no dependency on TensorRT/quantization/wildfire contributions; deliver benchmark/hardware/metrics/config/docs/examples/tests/results.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Generate original tiny ONNX models and deterministic input arrays locally as the required offline baseline. No other model, TensorRT or quantization issue is required. Optional public reference models must have verified code/weight licenses, immutable versions and SHA-256 digests.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Support at least CPU ONNX Runtime with explicit provider selection; GPU/vendor providers are optional adapters inside this directory with independently declared requirements.
- [ ] Offer independent benchmark commands and configurable input shape/layout, concrete batch sizes, warmups, measured iterations and thread settings; validate model input compatibility.
- [ ] Measure mean, median, P95 latency and throughput with documented synchronous timing and accelerator synchronization when relevant; distinguish inference-only from end-to-end boundaries.
- [ ] Measure peak process RAM and CPU utilization using a documented sampler/scope; distinguish peak observation from allocation size and normalize CPU percentage explicitly.
- [ ] Collect accelerator memory/utilization when supported, and power/energy only with suitable instrumentation/counters; retain unavailable metrics as null with explanation.
- [ ] Capture hardware identifier, CPU architecture/model, accelerator, available memory, OS/backend versions, precision, thermal/power/clock state, artifact checksum and aware timestamp.
- [ ] Export validated BenchmarkMetadata JSON records including units, energy source/boundaries/measured-or-estimated kind, repetitions and methodology; produce comparison tables without claiming incomparable runs are equivalent.
- [ ] Document separate clean installations for Raspberry Pi/Jetson/AMD64/GPU hosts, no automatic drivers and no dependency on TensorRT/quantization/wildfire contributions; deliver benchmark/hardware/metrics/config/docs/examples/tests/results.

## Testing requirements

Benchmark a generated tiny ONNX CPU model offline. Test statistics against known synthetic timing arrays, percentile/throughput units, invalid iterations/batch/shapes, unavailable sensors/counters, mocked heterogeneous hardware inventories and JSON validation. Physical platform comparisons are optional hardware-marked runs with actual raw results and provenance.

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

A universal hardware orchestration service, reliance on another benchmark/runtime issue, driver installation, theoretical energy substituted for measurement and flight certification.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
- [Jetson power and performance documentation](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/SD/PlatformPowerAndPerformance.html)
