"""Offline schema, serialization, tensor and artifact contracts."""

import hashlib
import json
from pathlib import Path

import jsonschema
import numpy as np
import pytest
from pydantic import ValidationError

from eo_models.core.artifacts import sha256_file, verify_artifact
from eo_models.core.exceptions import ArtifactError, InputError, MetadataError
from eo_models.core.interfaces import validate_input
from eo_models.core.metadata import BenchmarkMetadata, DatasetMetadata, ModelMetadata
from eo_models.core.validation import load_record, save_record

ROOT = Path(__file__).parents[2]
RECORDS = [
    (ModelMetadata, "model.yaml"),
    (DatasetMetadata, "dataset.yaml"),
    (BenchmarkMetadata, "benchmark.json"),
]


@pytest.mark.parametrize("kind,name", RECORDS)
@pytest.mark.parametrize("suffix", ["json", "yaml", "yml"])
def test_roundtrip(tmp_path, kind, name, suffix):
    record = load_record(ROOT / "tests/fixtures" / name, kind)
    path = tmp_path / f"record.{suffix}"
    save_record(record, path)
    assert load_record(path, kind) == record


@pytest.mark.parametrize("kind,name", RECORDS)
def test_schema_and_missing_fields(kind, name):
    record = load_record(ROOT / "tests/fixtures" / name, kind)
    schema_name = name.split(".")[0]
    schema = json.loads((ROOT / f"schemas/{schema_name}.schema.json").read_text())
    jsonschema.Draft202012Validator.check_schema(schema)
    jsonschema.validate(record.model_dump(mode="json"), schema)
    generated = kind.model_json_schema()
    generated["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    assert generated == schema
    for field, info in kind.model_fields.items():
        if info.is_required():
            data = record.model_dump()
            del data[field]
            with pytest.raises(ValidationError):
                kind.model_validate(data)
    with pytest.raises(ValidationError):
        kind.model_validate(dict(record.model_dump(), extra_typo=1))


@pytest.mark.parametrize("kind", [ModelMetadata, DatasetMetadata, BenchmarkMetadata])
@pytest.mark.parametrize("text", ["{}", "null", "[]", "unclosed: [", '{"x": NaN}'])
def test_invalid_serialized(tmp_path, kind, text):
    path = tmp_path / "invalid.yaml"
    path.write_text(text)
    with pytest.raises(MetadataError):
        load_record(path, kind)


def test_missing_invalid_extensions(tmp_path):
    with pytest.raises(MetadataError):
        load_record(tmp_path / "missing.json", ModelMetadata)
    with pytest.raises(MetadataError):
        load_record(tmp_path / "missing.txt", ModelMetadata)
    with pytest.raises(MetadataError):
        save_record(
            load_record(ROOT / "tests/fixtures/model.yaml", ModelMetadata), tmp_path / "bad.txt"
        )


@pytest.mark.parametrize(
    "mutation",
    [
        {"shape": [1, 2, 8, 8]},
        {"bands": ["b0", "b0", "b2"]},
        {"channel_axis": 8},
        {"layout": "NHWC"},
        {"dtype": "object"},
        {"shape": [True, 3, 8, 8]},
    ],
)
def test_invalid_model_inputs(mutation):
    data = load_record(ROOT / "tests/fixtures/model.yaml", ModelMetadata).model_dump()
    data["input"].update(mutation)
    with pytest.raises(ValidationError):
        ModelMetadata.model_validate(data)


@pytest.mark.parametrize(
    "layout,shape,axis",
    [
        ("NCHW", [2, 3, 8, 8], 1),
        ("NHWC", [2, 8, 8, 3], 3),
        ("CHW", [3, 8, 8], 0),
        ("CUSTOM", [2, 8, 3], 2),
    ],
)
def test_declared_layouts(layout, shape, axis):
    data = load_record(ROOT / "tests/fixtures/model.yaml", ModelMetadata).input.model_dump()
    data.update(layout=layout, shape=shape, channel_axis=axis)
    from eo_models.core.metadata import InputSpec

    spec = InputSpec.model_validate(data)
    validate_input(np.ones(shape, np.float32), spec)


@pytest.mark.parametrize(
    "value",
    [
        np.zeros((2, 3, 8, 8), np.float64),
        np.zeros((3, 8, 8), np.float32),
        np.zeros((0, 3, 8, 8), np.float32),
        np.full((1, 3, 8, 8), np.nan, np.float32),
        np.ma.ones((1, 3, 8, 8), dtype=np.float32),
    ],
)
def test_invalid_arrays(value):
    spec = load_record(ROOT / "tests/fixtures/model.yaml", ModelMetadata).input
    with pytest.raises(InputError):
        validate_input(value, spec)


@pytest.mark.parametrize("label", ["classification", "segmentation", "thermal_anomaly", "temporal"])
def test_dataset_types_and_invalid_dates(label):
    data = load_record(ROOT / "tests/fixtures/dataset.yaml", DatasetMetadata).model_dump()
    data["label_type"] = label
    DatasetMetadata.model_validate(data)
    data["acquisition_dates"].update(start="2026-11-28T00:00:00Z", end="2026-11-27T00:00:00Z")
    with pytest.raises(ValidationError):
        DatasetMetadata.model_validate(data)


def test_geography_and_resolution():
    data = load_record(ROOT / "tests/fixtures/dataset.yaml", DatasetMetadata).model_dump()
    data["geographic_coverage"].update(crs="EPSG:4326", bounds=[0, 0, 1, 1])
    DatasetMetadata.model_validate(data)
    data["geographic_coverage"]["bounds"] = [1, 1, 0, 0]
    with pytest.raises(ValidationError):
        DatasetMetadata.model_validate(data)


@pytest.mark.parametrize(
    "changes",
    [
        dict(measured_iterations=0),
        dict(precision="made-up"),
        dict(mean_latency_ms=-1),
        dict(mean_latency_ms=float("nan")),
        dict(input_shape=[2, 3, 8, 8]),
        dict(timestamp="2026-11-28T00:00:00"),
        dict(median_latency_ms=2, p95_latency_ms=1),
    ],
)
def test_benchmark_invalid(changes):
    data = load_record(ROOT / "tests/fixtures/benchmark.json", BenchmarkMetadata).model_dump()
    data.update(changes)
    with pytest.raises(ValidationError):
        BenchmarkMetadata.model_validate(data)


def test_energy_provenance_and_alternative_batch():
    data = load_record(ROOT / "tests/fixtures/benchmark.json", BenchmarkMetadata).model_dump()
    assert data["mean_latency_ms"] is None
    data.update(input_shape=[3, 8, 8], input_layout="CHW", batch_axis=None)
    data["energy"] = dict(
        value=1,
        unit="J",
        source="external meter",
        boundaries="whole board, run only",
        kind="measured",
        methodology="integrated measured power over time",
    )
    BenchmarkMetadata.model_validate(data)
    for missing in ["source", "boundaries", "unit", "kind"]:
        energy = data["energy"].copy()
        del energy[missing]
        with pytest.raises(ValidationError):
            BenchmarkMetadata.model_validate(dict(data, energy=energy))


def test_artifact_verification(tmp_path):
    path = tmp_path / "artifact.bin"
    content = b"original synthetic artifact" * 100000
    path.write_bytes(content)
    digest = hashlib.sha256(content).hexdigest()
    assert sha256_file(path) == digest
    assert verify_artifact(path, digest.upper()) == digest
    with pytest.raises(ArtifactError, match="mismatch"):
        verify_artifact(path, "0" * 64)
    with pytest.raises(ArtifactError, match="64"):
        verify_artifact(path, "invalid")
    with pytest.raises(ArtifactError, match="Cannot read"):
        verify_artifact(tmp_path / "missing", digest)
    with pytest.raises(ArtifactError):
        sha256_file(tmp_path)
