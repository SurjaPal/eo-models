"""Metadata validation CLI; never imports execution frameworks."""

from pathlib import Path
from typing import Annotated

import typer

from eo_models import __version__
from eo_models.core.artifacts import verify_artifact
from eo_models.core.exceptions import ArtifactError, MetadataError
from eo_models.core.metadata import BenchmarkMetadata, DatasetMetadata, ModelMetadata, Record
from eo_models.core.validation import load_record

app = typer.Typer(no_args_is_help=True)
model_app = typer.Typer(no_args_is_help=True)
benchmark_app = typer.Typer(no_args_is_help=True)
app.add_typer(model_app, name="model")
app.add_typer(benchmark_app, name="benchmark")
dataset_app = typer.Typer(no_args_is_help=True)
artifact_app = typer.Typer(no_args_is_help=True)
app.add_typer(dataset_app, name="dataset")
app.add_typer(artifact_app, name="artifact")


def version_callback(value: bool) -> None:
    if value:
        typer.echo(__version__)
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool, typer.Option("--version", callback=version_callback, is_eager=True)
    ] = False,
) -> None:
    """EO model and benchmark metadata tools."""


def read(path: Path, kind: type[Record]) -> Record:
    try:
        return load_record(path, kind)
    except MetadataError as exc:
        typer.echo(f"Invalid {kind.__name__}: {exc}", err=True)
        raise typer.Exit(code=2) from exc


@model_app.command("validate")
def model_validate(path: Path) -> None:
    read(path, ModelMetadata)
    typer.echo("Valid model metadata")


@model_app.command("inspect")
def model_inspect(path: Path) -> None:
    typer.echo(read(path, ModelMetadata).model_dump_json(indent=2))


@benchmark_app.command("validate")
def benchmark_validate(path: Path) -> None:
    read(path, BenchmarkMetadata)
    typer.echo("Valid benchmark metadata")


@dataset_app.command("validate")
def dataset_validate(path: Path) -> None:
    read(path, DatasetMetadata)
    typer.echo("Valid dataset metadata")


@artifact_app.command("verify")
def artifact_verify(path: Path, sha256: Annotated[str, typer.Option("--sha256")]) -> None:
    try:
        actual = verify_artifact(path, sha256)
    except ArtifactError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    typer.echo(f"Verified SHA-256: {actual}")


if __name__ == "__main__":
    app()
