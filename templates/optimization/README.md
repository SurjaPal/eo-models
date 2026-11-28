# Optimization contribution template

Copy this directory into your assigned contribution directory. Rename *.example files
and implement the files listed in structure.txt; no algorithms or fake metadata are supplied.
Use a dedicated virtualenv, install the eo-models base wheel, then your local dependency
manifests. Keep requirements-train.txt and requirements-inference.txt separate for models.
A CPU prediction command must never import training modules or install training dependencies.

Supply your own implementation, config, data/model adapters, independent synthetic tests,
examples and documentation. Use existing public or locally generated synthetic models
for optimization, inference and benchmarking. Do not import another contribution or any
other LeoTrek repository. Define all needed preprocessing with established libraries.

ci.json.example defines local dependency manifests and a tests directory; rename it to
ci.json only after implementing this contribution. The default runner installs pytest and
local requirements in a fresh virtualenv and selects tests excluding hardware. The shared
package is installed separately for metadata/validation. No central CI registration is needed.
If supplying a local pyproject.toml, set install_project=true; pip installs it only in this
contribution's environment. Optional smoke is an argv array, never shell text.

README must document clean installation, train/evaluate/predict or equivalent commands,
config defaults, input/output semantics, public APIs, resource constraints and limitations.
Record source/code/weights/data licenses separately. Use standard metadata JSON/YAML;
generate real checksums and measured results after execution. No invented accuracy/latency.
See docs/contribution-guide.md and the complete implemented examples/reference-model.
