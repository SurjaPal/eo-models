# Implemented synthetic reference contribution

A complete tiny NumPy logistic classifier: generated dataset, independent training,
held-out evaluation, JSON inference, portable export, metadata and measured local latency.
It is not a production wildfire model. No other model/dataset contribution is imported.
NumPy is this contribution's only ML dependency; no training framework is required.
Optional ONNX dependencies are installed only in this environment.

From the repository root, create a dedicated environment:

```bash
python -m venv /tmp/eo-reference-env
/tmp/eo-reference-env/bin/python -m pip install .
/tmp/eo-reference-env/bin/python -m pip install -r examples/reference-model/requirements-train.txt
/tmp/eo-reference-env/bin/python -m pip install ./examples/reference-model
/tmp/eo-reference-env/bin/eo-reference --output-dir /tmp/eo-reference-results
/tmp/eo-reference-env/bin/python -m pip install -r examples/reference-model/requirements-test.txt
(cd examples/reference-model && /tmp/eo-reference-env/bin/python -m pytest tests)
/tmp/eo-reference-env/bin/eo-models model validate /tmp/eo-reference-results/metadata.yaml
/tmp/eo-reference-env/bin/eo-models dataset validate /tmp/eo-reference-results/dataset.yaml
/tmp/eo-reference-env/bin/eo-models benchmark validate /tmp/eo-reference-results/benchmark.json
```

Inference-only environments install requirements-inference.txt and this local project;
`from reference_model.predict import predict` loads JSON weights without training imports.
Pass float32 NCHW arrays with b0,b1,b2 order, no normalization and finite values.
`export_json` serializes the model without pickle. `export_onnx` supports dynamic batch
opset 17/IR 9 when requirements-export.txt is explicitly installed. The optional parity
test then compares CPU ONNX predictions with NumPy. No drivers or CUDA are installed.

The CLI generates metadata.yaml, dataset.yaml, benchmark.json, model.json,
training-config.json, evaluation.json and prediction.json. `--seed` and `--steps` are
configurable; all effective training values are recorded. See config.yaml for default
values; it is a documentation example, not an implicit configuration loader.
Latency includes input validation and output allocation, excludes load/warmup and uses
three warmups/twenty samples. Memory/power/energy are unmeasured, not estimated.
API: dataset.generate, train.train, evaluate.evaluate, predict.predict,
export.export_json/export_onnx. See model-card.md for semantics and limitations.
