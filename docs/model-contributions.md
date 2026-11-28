# Complete model contributions

Use templates/model/structure.txt under your assigned models/<domain>/<name> directory.
Include model.py, dataset.py, transforms.py, train.py, evaluate.py, predict.py, export.py,
config.yaml, metadata.yaml, requirements-train.txt, requirements-inference.txt, model-card.md,
README.md, examples/, tests/, results/ and local ci.json (a local package structure is permitted
when justified). Own every stage. Do not import another model or wait for the dataset issue.

Choose an appropriate existing public dataset and verify its distribution/license/label semantics.
Document versions, citations, sensor/bands/order, grid/nodata, uncertainty, geographic/temporal
split isolation and independent preprocessing. Defaults use CHW/NCHW; declare alternatives.
Training records seeds, effective config/dependencies, losses, optimizer and checkpoints.
Inference-only manifests and imports must omit training modules. Export parity needs declared
tolerances, supported dimensions/operators and documented failures. Default tests use generated
small data and cover a complete CPU train/evaluate/predict/export path.

A model card describes intended use, applications/geography/sensors, class semantics, real and
synthetic evaluation separately, error cases, uncertainty, compute/memory limits, citations and
code/data/weights licenses. Do not present synthetic accuracy as wildfire intelligence.

Metadata includes immutable artifact location/version/format and real SHA-256. `sha256_file`
and `verify_artifact` in core.artifacts stream local files; CLI artifact verify provides the
same integrity check. Never pickle untrusted objects or treat checksum equality as trust.
Large datasets/weights belong in approved versioned releases or external artifact storage;
no automatic publication exists. Verify third-party redistribution permissions independently
for source, datasets and weights. Apache-2.0 code does not relicense those artifacts.
