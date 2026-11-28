"""Safe JSON/YAML records and streaming artifact verification."""

import json
from pathlib import Path
from typing import TypeVar

import yaml

from eo_models.core.exceptions import MetadataError
from eo_models.core.metadata import Record

T = TypeVar("T", bound=Record)


def load_record(path: str | Path, record_type: type[T]) -> T:
    path = Path(path)
    if path.suffix.lower() not in {".json", ".yaml", ".yml"}:
        raise MetadataError("Expected a .json, .yaml or .yml record")
    try:
        text = path.read_text(encoding="utf-8")
        data = json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)
        return record_type.model_validate(data)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        raise MetadataError(f"Invalid {record_type.__name__} at {path}: {exc}") from exc


def save_record(record: Record, path: str | Path) -> None:
    path = Path(path)
    data = record.model_dump(mode="json")
    if path.suffix.lower() == ".json":
        text = json.dumps(data, indent=2, allow_nan=False) + "\n"
    elif path.suffix.lower() in {".yaml", ".yml"}:
        text = yaml.safe_dump(data, sort_keys=False)
    else:
        raise MetadataError("Expected a .json, .yaml or .yml destination")
    path.write_text(text, encoding="utf-8")
