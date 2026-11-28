# Architecture

The repository is standalone: no other LeoTrek repository, submodule, proprietary service
or platform is a dependency. Interoperability uses documented tensors, GeoTIFF/COG,
GeoJSON, JSON/YAML metadata, ONNX when appropriate and SHA-256 artifact identities.
Contributions may implement geospatial I/O and processing using Rasterio/GDAL and other
established third-party libraries. No eo-toolkit API or planned feature is required.

## Shared foundation

`src/eo_models/core` contains Pydantic model/dataset/benchmark contracts, safe serialization,
streaming local artifact hashing/verification, clear exceptions, optional Protocol interfaces
and NumPy input validation. `cli.py` presents those APIs. No central training, acquisition,
inference backend, model registry or hardware framework is imposed. All ML/runtime dependencies
belong to individual contributions. Protocols are optional structural interfaces, not base
classes that must be inherited. Existing algorithms can retain their own implementations.

Schema version 1.0 is the initial unreleased contract; any future incompatible change requires
a new version and migration guidance. JSON Schema is generated from the Pydantic source.
Python validators additionally check band counts, axes, bounds, dates and percentile ordering.
Record loading rejects unknown fields and nonfinite numbers. Missing measurements stay null
or absent. Unknown memory inventory may be null. No remote artifact fetching is provided.
Validation is not a proof that artifacts are safe; load only trusted files. Hashing streams
1 MiB chunks and accepts regular readable local files; verify immutable artifacts before loading.

## Common conventions

Single image: CHW; batched image: NCHW. Metadata explicitly declares shape (null for dynamic
axes), layout, channel axis, dtype, normalization and ordered bands. The `bands` array is
both the required set and its exact order. Alternative layouts (NHWC, NCTHW, or a documented
custom layout) are permitted. No model must share another model's internal architecture.
Array validation cannot infer physical band identities or normalization from values.

Classification outputs declare probability/logit semantics, class IDs and decision threshold.
Detection declares hotspot/box/polygon coordinates, CRS or pixel convention and confidence.
Segmentation declares class axis, mask encoding, ignored/nodata labels and spatial grid.
Forecasting declares temporal axes, forecast horizons, probability semantics and uncertainty.
Geospatial adapters must preserve CRS, affine transform, extent/resolution and acquisition
times/sensors when relevant. Nodata and boolean valid-pixel masks (True=valid) are explicit;
do not silently map unknown pixels/labels to background. Never normalize using held-out data.

## Independent contributions

Every model owns its architecture, adapters, transforms, train/evaluate/predict/export,
configuration, dependency manifests, tests, examples, metadata and model card. Other contribution
types have corresponding templates. No contribution imports another contribution or waits for
another open issue. Optimization/inference/benchmark work brings its own public or synthetic
model. Shared contracts are already implemented and may be installed from this checkout/wheel.
Only the assigned directory normally changes. No mandatory central training framework exists.

The changed-contribution runner discovers local ci.json files and uses one new virtualenv per
contribution. Reserved README-only directories run no contribution jobs. Foundation changes
retest implemented contributions for compatibility; independent directory changes select only
that contribution. Tests run offline after installation; real dataset/hardware runs are optional.
No orchestration, satellite scheduling or proprietary execution behavior is included.
