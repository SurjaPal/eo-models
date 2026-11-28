# Independent contribution guide

Choose an open issue from the roadmap, discuss your intended approach and agree assignment
with maintainers. Complex end-to-end research issues are not good first issues. All thematic
milestones can progress simultaneously; none is a predecessor of another.

The complete starting foundation is on the `foundation/independent-contributions` review
branch until merged into main. Contributors can branch directly from that existing code;
there is no need to wait for another contribution.

Create a dedicated virtualenv or container in your assigned directory. Install the base package
from the root checkout/wheel for metadata, and only your contribution's declared dependencies.
Use the corresponding template's structure.txt. No other model, dataset, optimization or backend
contribution is a runtime or test dependency. Standardize formats rather than importing neighbors.
Models include their own data adapter, preprocessing, train/evaluate/infer/export and configuration.
Optimization/inference/benchmark contributions generate their own small reference model or use an
already available public model with verified licensing. Synthetic checks do not prove EO accuracy.

## CI without central edits

Provide ci.json in your contribution directory:

```json
{
  "python": "3.13",
  "requirements": ["requirements.txt", "requirements-test.txt"],
  "install_project": false,
  "test_paths": ["tests"],
  "smoke": []
}
```

The runner installs the shared lightweight package and your manifests in a new virtualenv,
optionally installs your local pyproject if install_project is true, then runs pytest on your
local test paths with `-m 'not hardware'`. `smoke` is an optional argv array, e.g.
`["python", "examples/synthetic_demo.py"]`; it is never shell text. Paths cannot escape your
directory. Manifests include CPU-only test dependencies; hardware extras remain opt-in.
Select a supported Python 3.11–3.14 value; do not edit central workflows to register yourself.
A README-only reservation has no ci.json and no contribution test job. Implementation changes
without ci.json fail discovery so new code cannot silently skip validation. Deleted contributions
are ignored; foundation/schema changes discover all implemented contributions for compatibility.

Tests cover deterministic synthetic end-to-end execution, malformed/missing inputs, dtype/layout,
mask/nodata handling, serialization, cleanup and error paths. Network acquisition uses mocks.
Optional real evaluations document dataset versions, rights, leakage-resistant geographic/temporal
splits, seeds, config, dependencies and hardware. Export parity specifies tolerances and operators.

README includes exact clean installation and every execution command, API/CLI contract,
configuration fields, formats, semantics, expected outputs, citations, tested hardware and known
limitations. Models also include a model card and complete metadata; datasets include dataset
metadata. Benchmark records include actual hardware, artifact digest and methodology.

Use branches such as feat/123-unet and small reviewable commits. PRs link the issue, describe
behavior/results, list exact checks and identify optional runs that were not performed. Primarily
modify the assigned directory. Shared API changes require a separate focused design discussion.
Do not assign yourself others' work, close active issues or replace shared infrastructure casually.
