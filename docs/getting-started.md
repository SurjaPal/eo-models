# Getting started

Python 3.11–3.14 is supported by the foundation; Python 3.13 is the local reference environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install .
eo-models --help
eo-models --version
eo-models model validate tests/fixtures/model.yaml
eo-models model inspect tests/fixtures/model.yaml
eo-models dataset validate tests/fixtures/dataset.yaml
eo-models benchmark validate tests/fixtures/benchmark.json
eo-models artifact verify /path/to/model.onnx --sha256 YOUR_64_HEX_DIGEST
```

Success exits 0; missing/invalid metadata or artifacts and command usage exit 2. No framework
imports occur in these commands. The base requires NumPy, Pydantic, PyYAML and Typer only.

The implemented [reference contribution](../examples/reference-model/README.md) shows a clean,
independent environment and a complete synthetic training/evaluation/inference/export example.
Its default artifact is portable JSON weights; optional ONNX export/runtime dependencies are
local to that project. Future contributions supply independent dependency files, including
separate training and inference dependencies. Never install every contribution into one venv.

ARM64/AMD64 use the same contracts. Native wheel availability depends on library, OS and Python
version; contributions must document their tested versions and vendor constraints. Choose
Python 3.11–3.13 on older vendor images as needed. GPU/driver installations are always explicit.
For PyTorch on Linux select the official CPU wheel index for CPU-only environments. No training
or inference framework is installed by the base package. Container execution may install the
base wheel plus one contribution; no other service or LeoTrek account is needed.
