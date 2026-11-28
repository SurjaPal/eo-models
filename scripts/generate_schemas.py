"""Generate committed JSON Schemas; run from the repository root."""

import json
from pathlib import Path

from eo_models.core.metadata import BenchmarkMetadata, DatasetMetadata, ModelMetadata

for name, model in [
    ("model", ModelMetadata),
    ("dataset", DatasetMetadata),
    ("benchmark", BenchmarkMetadata),
]:
    schema = model.model_json_schema()
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    Path(f"schemas/{name}.schema.json").write_text(json.dumps(schema, indent=2) + "\n")
