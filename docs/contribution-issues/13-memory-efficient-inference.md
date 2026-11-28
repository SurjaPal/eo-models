<!-- eo-models-contribution:memory-efficient-inference -->

## Background and motivation

Large EO rasters exceed edge/space-device RAM, requiring bounded input/output processing and auditable geospatial reconstruction.

## Objective

Deliver an independent windowed ONNX raster inference pipeline with bounded memory, overlap handling and reproducible full/tiled comparisons. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `inference/memory-efficient-inference/`.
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

1. Supply its own synthetic/public ONNX reference model, ONNX Runtime CPU execution setup and isolated inference/test dependencies.
2. Implement window-based Rasterio/GDAL reads with configurable tile width/height, overlap/halo, batch size and explicit maximum buffered tiles.
3. Never read the full input or allocate full-sized in-memory output/accumulator during selected windowed execution; write outputs incrementally or use bounded disk-backed accumulation.
4. Document edge padding, valid-core cropping/blending, model receptive-field effects and per-tile normalization; preserve ordered channels, dtype and input conventions.
5. Handle nodata/valid masks and preserve CRS, affine transform, dimensions, bounds/resolution and output class encoding in reconstructed segmentation products.
6. Provide deterministic overlap merging and progress/error handling; close datasets/sessions and account for Rasterio block/cache and prefetch costs.
7. Measure latency and peak process memory against full-image inference on suitable small inputs; test that increasing raster area at fixed tile/batch does not imply full-raster RAM allocation.
8. Export validated model/benchmark metadata, configs, inference/benchmark commands, examples/tests and documented memory/performance tradeoffs.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Generate an original tiny ONNX segmentation/identity model and synthetic georeferenced raster fixtures locally; no external satellite data or weights are needed. License generated artifacts under the contribution’s declared code license. Optional public models need independently verified licenses and hashes.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Supply its own synthetic/public ONNX reference model, ONNX Runtime CPU execution setup and isolated inference/test dependencies.
- [ ] Implement window-based Rasterio/GDAL reads with configurable tile width/height, overlap/halo, batch size and explicit maximum buffered tiles.
- [ ] Never read the full input or allocate full-sized in-memory output/accumulator during selected windowed execution; write outputs incrementally or use bounded disk-backed accumulation.
- [ ] Document edge padding, valid-core cropping/blending, model receptive-field effects and per-tile normalization; preserve ordered channels, dtype and input conventions.
- [ ] Handle nodata/valid masks and preserve CRS, affine transform, dimensions, bounds/resolution and output class encoding in reconstructed segmentation products.
- [ ] Provide deterministic overlap merging and progress/error handling; close datasets/sessions and account for Rasterio block/cache and prefetch costs.
- [ ] Measure latency and peak process memory against full-image inference on suitable small inputs; test that increasing raster area at fixed tile/batch does not imply full-raster RAM allocation.
- [ ] Export validated model/benchmark metadata, configs, inference/benchmark commands, examples/tests and documented memory/performance tradeoffs.

## Testing requirements

Generate rasters larger than several tiles with non-divisible edges, overlaps, rotated transforms where supported and nodata islands. Assert windowed reads, bounded batch/buffers, correct coverage/grid reconstruction and full/tiled parity for a local model with known receptive field. Isolate memory tests and tolerances for allocator/cache noise.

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

eo-toolkit dependency, requiring any wildfire model issue, distributed/split execution, global raster preprocessing framework and automatic hardware placement.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [Rasterio windowed reads and writes](https://rasterio.readthedocs.io/en/stable/topics/windowed-rw.html)
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)
