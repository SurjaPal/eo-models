<!-- eo-models-contribution:jetson-optimization -->

## Background and motivation

Jetson acceleration needs device/version-specific validation and measured runtime costs without forcing GPU dependencies onto CPU contributors.

## Objective

Deliver an independently executable TensorRT inference/optimization toolkit with a local reference model, CPU/mocked tests and opt-in real Jetson measurement. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `inference/jetson-optimization/`.
Expected files (an equivalent local package layout is permitted with documentation):

```text
inference.py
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

1. Provide a local synthetic/public ONNX model and an appropriate CPU ONNX Runtime or native TensorRT FP32 baseline; do not consume quantization/benchmark contributions.
2. Implement TensorRT engine build/load/inference, supported FP32/FP16/INT8 configurations and required representative calibration/explicit quantization within this directory.
3. Detect device, compute capability, JetPack/TensorRT/CUDA compatibility and provider availability; document exact tested version combinations and engine portability restrictions.
4. Validate shape/batch/precision compatibility and output parity against the chosen baseline; report unsupported precision rather than silently changing it.
5. Implement synchronized warmup/repeated latency and throughput measurement, including allocations/transfers as explicitly documented and idempotent resource cleanup.
6. Measure process/accelerator memory and power/energy when suitable counters/instrumentation exist; declare whole-board/GPU boundaries, sampling/source/units and estimates separately.
7. Record power mode, clocks, temperature/throttling, software/hardware settings, artifact/engine hashes and standardized benchmark records; no invented unavailable metrics.
8. Separate CPU-safe requirements from optional Jetson/TensorRT dependencies; never install drivers/CUDA automatically. Deliver inference/benchmark/config/docs/examples/tests/results with optional physical validation instructions.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Generate an original small ONNX model plus representative calibration/test inputs inside this directory. This path has no weight redistribution issues or external contribution prerequisites. Optional public models need separately reviewed licenses, source/version and checksums.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Provide a local synthetic/public ONNX model and an appropriate CPU ONNX Runtime or native TensorRT FP32 baseline; do not consume quantization/benchmark contributions.
- [ ] Implement TensorRT engine build/load/inference, supported FP32/FP16/INT8 configurations and required representative calibration/explicit quantization within this directory.
- [ ] Detect device, compute capability, JetPack/TensorRT/CUDA compatibility and provider availability; document exact tested version combinations and engine portability restrictions.
- [ ] Validate shape/batch/precision compatibility and output parity against the chosen baseline; report unsupported precision rather than silently changing it.
- [ ] Implement synchronized warmup/repeated latency and throughput measurement, including allocations/transfers as explicitly documented and idempotent resource cleanup.
- [ ] Measure process/accelerator memory and power/energy when suitable counters/instrumentation exist; declare whole-board/GPU boundaries, sampling/source/units and estimates separately.
- [ ] Record power mode, clocks, temperature/throttling, software/hardware settings, artifact/engine hashes and standardized benchmark records; no invented unavailable metrics.
- [ ] Separate CPU-safe requirements from optional Jetson/TensorRT dependencies; never install drivers/CUDA automatically. Deliver inference/benchmark/config/docs/examples/tests/results with optional physical validation instructions.

## Testing requirements

Use dependency-injected/mock TensorRT/device/power APIs for ordinary CPU tests of engine config, unsupported devices, precision routing, shapes, errors and cleanup. Include an independently generated ONNX CPU smoke path. Physical Jetson parity/performance tests are explicitly marked hardware and run only on opted-in devices.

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

Automatic JetPack/driver installation, requiring physical Jetson for standard tests, other issue dependencies, cross-device scheduling and claiming unmeasured device speedups.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [NVIDIA TensorRT official documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/)
- [Jetson power and performance documentation](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/SD/PlatformPowerAndPerformance.html)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
