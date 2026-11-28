"""Validate committed foundation examples without importing any ML framework."""

from pathlib import Path

from eo_models.core.metadata import BenchmarkMetadata, DatasetMetadata, ModelMetadata
from eo_models.core.validation import load_record

for filename, kind in [
    ("model.yaml", ModelMetadata),
    ("dataset.yaml", DatasetMetadata),
    ("benchmark.json", BenchmarkMetadata),
]:
    load_record(Path("tests/fixtures") / filename, kind)
    print(f"Valid: {filename}")
