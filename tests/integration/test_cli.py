"""CLI execution never requires a model framework."""

from pathlib import Path

import pytest
from typer.testing import CliRunner

from eo_models import __version__
from eo_models.cli import app
from eo_models.core.artifacts import sha256_file

FIXTURES = Path(__file__).parents[1] / "fixtures"
pytestmark = pytest.mark.integration


@pytest.mark.parametrize(
    "args",
    [
        ["--help"],
        ["--version"],
        ["model", "validate", str(FIXTURES / "model.yaml")],
        ["model", "inspect", str(FIXTURES / "model.yaml")],
        ["dataset", "validate", str(FIXTURES / "dataset.yaml")],
        ["benchmark", "validate", str(FIXTURES / "benchmark.json")],
    ],
)
def test_commands(args):
    result = CliRunner().invoke(app, args)
    assert result.exit_code == 0, result.output
    if args == ["--version"]:
        assert result.output.strip() == __version__


def test_artifact_and_errors(tmp_path):
    path = tmp_path / "model.onnx"
    path.write_bytes(b"synthetic bytes, not a real ONNX graph")
    assert (
        CliRunner()
        .invoke(app, ["artifact", "verify", str(path), "--sha256", sha256_file(path)])
        .exit_code
        == 0
    )
    result = CliRunner().invoke(app, ["artifact", "verify", str(path), "--sha256", "0" * 64])
    assert result.exit_code == 2
    assert "mismatch" in result.output
    for kind in ["model", "dataset", "benchmark"]:
        result = CliRunner().invoke(app, [kind, "validate", str(tmp_path / "missing.yaml")])
        assert result.exit_code == 2
        assert "Invalid" in result.output
