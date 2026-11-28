# Dependency and hardware compatibility

The base requires NumPy, Pydantic, PyYAML and Typer, with development tooling in the dev extra.
No PyTorch, TensorFlow, ONNX, ONNX Runtime, CUDA or TensorRT is a base dependency. The isolated
reference project declares NumPy and optional ONNX/ONNX Runtime extras in its own pyproject.
Each future contribution owns its own manifests and compatibility documentation.

On 2026-11-28 public PyPI wheel metadata was checked for NumPy 2.5.5, Pydantic 2.14.4,
Pydantic-core 2.50.5, PyYAML 6.0.4, Typer 0.29.3, ONNX 1.23.2 and ONNX Runtime 1.32.0.
Linux AMD64/ARM64 and macOS ARM64 wheel distributions were present for the tested Python 3.13.
The newest NumPy release omits Python 3.11; declared bounds allow compatible older releases.
The foundation CI resolves each supported Python 3.11–3.14 version independently.

Wheel metadata is packaging evidence, not execution or device validation. No Raspberry Pi,
Jetson or flight hardware claim follows. Vendor images may need older Python versions/builds.
For CPU-only PyTorch contributions explicitly choose the official CPU index; default Linux
framework wheels may install CUDA components. Never install drivers or GPU toolkits automatically.
See public [PyPI](https://pypi.org/) and [PyTorch CPU index](https://download.pytorch.org/whl/cpu).
