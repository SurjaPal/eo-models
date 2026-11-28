# Metadata contracts (schema 1.0)

`eo_models.core.metadata` exports ModelMetadata, DatasetMetadata and BenchmarkMetadata.
`load_record(path, Type)` and `save_record(record, path)` from core.validation support JSON,
YAML and YML. YAML uses safe loading; metadata errors include the path and validation cause.
JSON schemas under schemas/ are generated and committed. CLI validation additionally performs
cross-field checks that JSON Schema cannot express; do not rely on external schema alone.

ModelMetadata: identifier, name/version, architecture/domain/task/description/license,
training_datasets with independent licenses, artifact location/format/SHA-256, input sensor,
modality, ordered bands, shape/layout/channel_axis/dtype/normalization, output format/layout,
shape/semantics/classes, supported_backends, hardware_architectures, precisions,
evaluation_metrics, benchmark_references and known_limitations. Bands are a list in exact
input order. Shapes include batch where declared, with null for dynamic axes. Output semantics
must explain task-specific axes, thresholds, coordinates, forecast horizons and validity.
Required provenance may not be replaced with guessed values. Unknown scores remain null/absent.

DatasetMetadata: identifier/version, source_url/license/sensor, acquisition_dates with optional
aware start/end and explanation, geographic_coverage with optional CRS/bounds, ordered bands,
optional spatial_resolution (x/y/unit/description), label_type (classification, segmentation,
thermal_anomaly, temporal, mixed), label_generation_methodology, split_methodology, limitations
and citations. Generated datasets explicitly state no real acquisition/geographic coverage.
Unknown resolution is null. Record uncertainty, unknown labels and geographic/temporal separation.

BenchmarkMetadata: model_identifier/version and digest, hardware identifier/CPU architecture/
CPU model/optional GPU, available memory (bytes or null), OS/runtime/version/precision,
concrete input shape/layout/batch_axis/batch_size, thread configuration, warmups/iterations,
latency and throughput, process/accelerator peaks, optional utilization/power/energy, methodology
and aware timestamp. See benchmarking.md for units and measurement boundaries.

Examples in tests/fixtures validate every contract without publishing real model weights.
Generated reference contribution metadata carries an actual checksum and measured local latency.
This is the initial unreleased schema; future incompatible versions require explicit migrations.
