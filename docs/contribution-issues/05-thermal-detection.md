<!-- eo-models-contribution:thermal-detection -->

## Background and motivation

Thermal observations can reveal active-fire anomalies under conditions where optical appearance is ambiguous, but calibration, invalid pixels and false alarms must be explicit.

## Objective

Deliver an independent thermal-IR detection pipeline from public observations to hotspot/confidence outputs and evaluated resource requirements. This is a complete independently usable contribution, not a shared infrastructure prerequisite.

## Implementation location

The implemented foundation is available on the review branch
[`foundation/independent-contributions`](https://github.com/leotrek/eo-models/tree/foundation/independent-contributions).
Start a feature branch from that code (or main after it merges); no other contribution needs
to be implemented first. This issue owns its complete pipeline and local dependency environment.

Primary directory: `models/wildfire/thermal-detection/`.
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

1. Select a public thermal EO dataset and appropriate reference labels; document radiance/brightness-temperature units, calibration, spectral response, geolocation and spatial resolution.
2. Implement independent local loading/preparation; remote acquisition is optional and must be mocked in standard tests. Document access credentials for optional real runs without bundling them.
3. Implement a justified thermal anomaly or active-fire method with configurable contextual background handling and calibrated/explicitly heuristic confidence.
4. Handle invalid/saturated observations, cloud/quality masks, sensor nodata, background temperature variation and uncertainty; missing pixels must not silently become negatives.
5. Produce hotspots with pixel/geographic coordinates, timestamp, sensor, confidence and documented detection threshold; preserve geospatial metadata.
6. Evaluate precision/recall/F1, false-alarm rate and matching tolerance against suitable independently documented reference observations; identify label dependence.
7. Measure artifact/method size, inference latency and process memory under documented CPU conditions; unsupported metrics remain unavailable.
8. Provide its own adapters, transforms, configuration, executable inference/evaluation, optional learned training if applicable, manifests, metadata/model card and synthetic example. A contextual detector may justify a non-learned fit/configuration stage.

Use established third-party libraries appropriate to the method. Python 3.11+ is the foundation target; document any hardware-compatible interpreter constraints locally. Declare input spectral bands/order, dtype, normalization and layout (CHW/NCHW by default, alternatives explicitly declared). Outputs must document probabilities/logits, classes, coordinates/grids or temporal horizons as relevant. Preserve acquisition/geospatial metadata and explicitly handle nodata/unknown labels. Standard records and SHA-256 utilities already exist in `eo_models.core`; these are lightweight contracts, not a mandatory centralized training or inference framework.

## Reference datasets or models

NASA VNP02IMG is a verified public thermal/radiance product candidate and FIRMS offers active-fire observations for contextual comparison, not independent ground truth. A complete paired radiance/independent-validation dataset and its precise product rights have not been verified here: select/version one, verify NASA product-use/citation terms and document licensing/access before real evaluation. Local synthetic arrays enable immediate implementation.

Reference availability and stated rights were checked on 2026-11-28. Recheck the exact version/product/weight terms you select. Public download availability is not automatic permission to redistribute every derivative. Where no suitable complete real benchmark is verified above, justified dataset/model selection and rights review are part of this issue; start immediately with local synthetic fixtures rather than waiting for another issue.

## Acceptance criteria

- [ ] A fresh environment can install only this contribution’s dependencies and execute its documented synthetic end-to-end example without any external data, credentials, GPU or other LeoTrek repository.
- [ ] All technical requirements below are implemented and tested, with effective configuration, seed/version provenance and task/output semantics documented.
- [ ] Local ci.json selects CPU-only dependency manifests/tests and a clean isolated CI run passes without modifying central infrastructure.
- [ ] Generated metadata validates using the already implemented core/CLI; artifact hashes match actual exported bytes and unknown measurements remain null/absent.
- [ ] Real-data/model references, code licenses, dataset licenses and pretrained-weight redistribution rights are recorded independently; large artifacts stay outside Git.
- [ ] Measured results include methodology and actual environment; synthetic metrics are explicitly identified and never advertised as real wildfire accuracy.
- [ ] Select a public thermal EO dataset and appropriate reference labels; document radiance/brightness-temperature units, calibration, spectral response, geolocation and spatial resolution.
- [ ] Implement independent local loading/preparation; remote acquisition is optional and must be mocked in standard tests. Document access credentials for optional real runs without bundling them.
- [ ] Implement a justified thermal anomaly or active-fire method with configurable contextual background handling and calibrated/explicitly heuristic confidence.
- [ ] Handle invalid/saturated observations, cloud/quality masks, sensor nodata, background temperature variation and uncertainty; missing pixels must not silently become negatives.
- [ ] Produce hotspots with pixel/geographic coordinates, timestamp, sensor, confidence and documented detection threshold; preserve geospatial metadata.
- [ ] Evaluate precision/recall/F1, false-alarm rate and matching tolerance against suitable independently documented reference observations; identify label dependence.
- [ ] Measure artifact/method size, inference latency and process memory under documented CPU conditions; unsupported metrics remain unavailable.
- [ ] Provide its own adapters, transforms, configuration, executable inference/evaluation, optional learned training if applicable, manifests, metadata/model card and synthetic example. A contextual detector may justify a non-learned fit/configuration stage.

## Testing requirements

Generate temperature/radiance arrays with known injected hotspots, gradients, missing/cloud/saturated pixels and varying backgrounds. Test absent anomalies, all-invalid windows, confidence ranges, timestamps/coordinates and deterministic output. Mock acquisition; no fusion contribution or physical sensor required.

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

Depending on optical-thermal fusion, treating FIRMS-derived labels as independent truth, emergency alerting or claiming sensor precision beyond native resolution.

Satellite scheduling, constellation orchestration, distributed/split inference, proactive data movement, dynamic model placement, proprietary runtimes/model-selection algorithms and commercial platform integration are excluded. Do not publish packages, model weights or datasets automatically and do not assign other contributors.

## References

- [NASA VIIRS VNP02IMG product description](https://ladsweb.modaps.eosdis.nasa.gov/missions-and-measurements/products/VNP02IMG/)
- [NASA FIRMS archive access](https://firms.modaps.eosdis.nasa.gov/download/)
- [VIIRS 375 m contextual active-fire algorithm](https://doi.org/10.1016/j.rse.2013.12.008)
