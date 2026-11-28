"""Selection cannot couple unrelated contributions or silently skip implementations."""

import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "contributions", Path(__file__).parents[2] / "scripts/contributions.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def manifest(root, path):
    target = root / path
    target.mkdir(parents=True, exist_ok=True)
    (target / "ci.json").write_text(json.dumps(dict(python="3.13")))


def test_isolated_selection(tmp_path):
    a = "models/wildfire/a"
    b = "optimization/b"
    manifest(tmp_path, a)
    manifest(tmp_path, b)
    assert module.discover([a + "/model.py"], tmp_path) == [dict(path=a, python="3.13")]
    assert len(module.discover(["src/eo_models/core/metadata.py"], tmp_path)) == 2
    assert module.discover(["docs/roadmap.md"], tmp_path) == []


def test_reserved_deleted_and_missing_manifest(tmp_path):
    name = "datasets/wildfire/new"
    (tmp_path / name).mkdir(parents=True)
    assert module.discover([name + "/README.md"], tmp_path) == []
    with pytest.raises(ValueError, match="ci.json"):
        module.discover([name + "/dataset.py"], tmp_path)
    assert module.discover(["optimization/deleted/optimize.py"], tmp_path) == []
    with pytest.raises(ValueError):
        module.contribution_root("../models/x/model.py")
    with pytest.raises(ValueError):
        module.local_path(tmp_path, "../escape")


def test_manifest_python(tmp_path):
    manifest(tmp_path, "optimization/x")
    (tmp_path / "optimization/x/ci.json").write_text('{"python":"2.7"}')
    with pytest.raises(ValueError):
        module.discover(["optimization/x/optimize.py"], tmp_path)
