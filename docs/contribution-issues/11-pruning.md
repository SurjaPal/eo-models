<!-- eo-models-contribution:pruning -->

## Background and motivation

Structured pruning may reduce dense execution costs, but parameter sparsity and operation counts alone do not demonstrate faster EO inference.

## Objective

Deliver a complete standalone structured pruning, optional fine-tuning, quality evaluation and measured resource comparison pipeline. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `optimization/pruning/`.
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

1. Implement an independently available/generated reference model and local adapter, preprocessing, baseline quality evaluation and inference.
2. Implement configurable structured channel/filter pruning ratios and eligibility rules, including consistency of downstream shapes and dependent layers.
3. Materialize smaller executable dense structures where claimed, rather than presenting zeroed masks as parameter/storage or latency reductions.
4. Support optional seeded fine-tuning with independent config/data, checkpoints and comparison against the unpruned model under identical splits.
5. Compare prediction quality, actual parameter counts, serialized artifact bytes and estimated operations separately from measured latency.
6. Measure CPU latency and peak process memory with matched shapes/batch/warmups/threads; state kernels/hardware where theoretical savings fail to produce speedups.
7. Export independently loadable pruned artifacts plus model metadata and standardized benchmark records with real hashes and unavailable measurements marked null.
8. Provide optimize/evaluate/benchmark commands, own requirements/config, reproducible examples/tests and results documenting pruning/fine-tuning tradeoffs.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

Provide an original small locally generated network and synthetic train/evaluation data with explicit code/artifact licensing. It must run without downloading weights or consuming any other issue. Optional public reference models require verified licenses, versioned source and hashes.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Implement an independently available/generated reference model and local adapter, preprocessing, baseline quality evaluation and inference.
- [ ] Implement configurable structured channel/filter pruning ratios and eligibility rules, including consistency of downstream shapes and dependent layers.
- [ ] Materialize smaller executable dense structures where claimed, rather than presenting zeroed masks as parameter/storage or latency reductions.
- [ ] Support optional seeded fine-tuning with independent config/data, checkpoints and comparison against the unpruned model under identical splits.
- [ ] Compare prediction quality, actual parameter counts, serialized artifact bytes and estimated operations separately from measured latency.
- [ ] Measure CPU latency and peak process memory with matched shapes/batch/warmups/threads; state kernels/hardware where theoretical savings fail to produce speedups.
- [ ] Export independently loadable pruned artifacts plus model metadata and standardized benchmark records with real hashes and unavailable measurements marked null.
- [ ] Provide optimize/evaluate/benchmark commands, own requirements/config, reproducible examples/tests and results documenting pruning/fine-tuning tradeoffs.

## Testing requirements

Prune a small generated network at zero and nonzero ratios, test invalid/extreme ratios, channel connectivity/shape invariants, checkpoint reload, optional fine-tuning and prediction/resource record consistency. Tests must not require GPU, public downloads or another model issue.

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

Unstructured sparsity as a substitute for structured pruning, modifying other model architectures, hardware-specific compilers, production training infrastructure and claiming FLOP reductions are measured speedups.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [PyTorch pruning tutorial](https://docs.pytorch.org/tutorials/intermediate/pruning_tutorial.html)
- [Pruning Filters for Efficient ConvNets](https://arxiv.org/abs/1608.08710)
