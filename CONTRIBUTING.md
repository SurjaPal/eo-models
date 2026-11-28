# Contributing to eo-models

Maintained by LeoTrek AI GmbH. Read CODE_OF_CONDUCT.md, docs/architecture.md and the
[contribution guide](docs/contribution-guide.md). Choose an open roadmap issue, discuss scope
and your approach with maintainers, and use a branch such as feat/123-independent-pipeline.

Every contribution is independently installable, executable and testable. Use an isolated venv
or container with its own dependency manifests, tests, config, docs and examples. Primarily
change the assigned contribution directory. Do not depend on another open issue, another
contribution, any other LeoTrek repository or proprietary component. Models own their complete
data/training/evaluation/inference pipeline. Other types bring existing public/synthetic models.

Follow templates/<type>/structure.txt and provide local ci.json; no central CI edit is required.
CPU inference must not require training dependencies or automatic CUDA/driver installation.
Use typed public APIs and Ruff; run required checks in docs/development.md. Tests must run
with synthetic fixtures offline without GPUs, credentials, external datasets or unfinished work.
Mark physical hardware runs separately and report whether they actually ran.

Model metadata must declare identifier/version, provenance/license/checksum, architecture/task,
input bands/order/layout/dtype/normalization, output/class semantics, supported hardware/runtime,
evaluation references and limitations. See docs/model-metadata.md. Unknown measurements stay null
or absent. Include a model card, clean install/execute commands, reproducible config, APIs,
examples and known limitations. Separate synthetic scores from real-world EO evaluation.

PRs link the issue and explain behavior, verification, resource impact, license/provenance and
untested configurations. Keep unrelated changes separate. Update local docs/results as needed.
Do not modify another contribution without discussion; all roadmap issues can proceed together.

Contributions are prepared under Apache-2.0 subject to LICENSE; confirm the right to submit and
retain attribution. Dataset, code and pretrained weights licenses are independent. Verify rights
before redistribution and distribute large artifacts through versioned releases/external storage
with SHA-256, never directly in Git. No package/artifact publication occurs automatically.
LeoTrek public release approval remains outstanding following the observed open-source policy.
