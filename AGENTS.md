# Coding agent instructions

- Keep this repository standalone. No dependency on any other LeoTrek repository, private
  component, Git submodule or proprietary service. Standard formats define interoperability.
- Shared foundation belongs in src/eo_models/core and the metadata CLI. Keep it minimal.
- Each contribution is independently installable, executable and testable. Primarily change
  the assigned contribution directory. Do not modify another contribution or central CI
  merely to register a contribution. All 15 roadmap contributions may progress simultaneously.
- No contribution may depend on another unfinished issue. Include its own adapters, preprocessing,
  training, evaluation, inference, dependency manifests, synthetic tests, docs and examples.
- Keep heavyweight frameworks out of base dependencies. CPU inference must not install training
  dependencies. Never install CUDA, TensorRT or drivers automatically.
- Reserve future contribution directories with README files only; initialization does not
  implement production models, optimization or benchmark tools.
- Use Python 3.11-compatible syntax, typed public APIs, Ruff and strict Mypy.
- Preserve band order, layouts, dtype, acquisition times, geospatial metadata and validity.
- Default tests are deterministic, offline and CPU-only. Hardware tests need explicit markers.
- Run foundation/reference tests, CLI/schema/artifact validation, Ruff, Mypy and python -m build.
- Update generated schemas, relevant docs and CHANGELOG for contract changes.
- Do not publish packages or model artifacts without an approved release process. Issue publication
  may be performed when explicitly authorized. Record actual issue URLs; never invent results.
