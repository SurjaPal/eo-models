"""Versioned, framework-independent model contracts."""

from typing import Annotated, Literal, Self

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

Text = Annotated[str, Field(min_length=1)]
Positive = Annotated[int, Field(gt=0, strict=True)]
Shape = Annotated[list[Positive | None], Field(min_length=1)]
Checksum = Annotated[str, Field(pattern=r"^[a-f0-9]{64}$")]
Task = Literal[
    "classification", "object_detection", "semantic_segmentation", "regression", "forecasting"
]
Precision = Literal["float32", "float16", "float64", "int8", "uint8", "int32", "int64"]


class Record(BaseModel):
    """Reject typos and nonfinite measurements; validate assignments."""

    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, validate_assignment=True)


class DatasetReference(Record):
    name: Text
    version: Text
    location: Text
    license: Text


class Artifact(Record):
    location: Text
    sha256: Checksum
    format: Text


class Normalization(Record):
    method: Literal["none", "scale_offset", "standardize", "custom"]
    description: Text
    parameters: dict[str, float | list[float]] = Field(default_factory=dict)


class InputSpec(Record):
    sensor: Text
    modality: Literal["optical", "multispectral", "thermal", "radar", "multimodal", "synthetic"]
    bands: Annotated[list[Text], Field(min_length=1)]
    shape: Shape
    dtype: Precision
    layout: Text
    channel_axis: int = Field(ge=0)
    normalization: Normalization

    @model_validator(mode="after")
    def consistent_bands(self) -> Self:
        if self.layout in {"CHW", "NCHW", "NHWC", "HWC", "NCTHW"}:
            if len(self.layout) != len(self.shape) or self.channel_axis != self.layout.index("C"):
                raise ValueError("layout, shape rank and channel_axis must agree")
        if self.channel_axis >= len(self.shape):
            raise ValueError("channel_axis must be inside shape")
        if self.shape[self.channel_axis] != len(self.bands):
            raise ValueError("channel dimension must equal ordered band count")
        if len(set(self.bands)) != len(self.bands):
            raise ValueError("bands must be unique")
        return self


class ClassDefinition(Record):
    id: int = Field(ge=0)
    name: Text
    description: Text


class OutputSpec(Record):
    shape: Shape
    format: Text
    layout: Text | None = None
    semantics: Text
    classes: list[ClassDefinition]

    @model_validator(mode="after")
    def unique_classes(self) -> Self:
        if len({c.id for c in self.classes}) != len(self.classes):
            raise ValueError("class IDs must be unique")
        return self


class ModelMetadata(Record):
    schema_version: Literal["1.0"]
    identifier: Text
    name: Text
    version: Text
    architecture: Text
    application_domain: Text
    task: Task
    description: Text
    license: Text
    training_datasets: list[DatasetReference]
    artifact: Artifact
    input: InputSpec
    output: OutputSpec
    supported_backends: Annotated[list[Text], Field(min_length=1)]
    hardware_architectures: Annotated[list[Literal["arm64", "amd64"]], Field(min_length=1)]
    precisions: Annotated[list[Precision], Field(min_length=1)]
    evaluation_metrics: dict[str, float | None] = Field(default_factory=dict)
    benchmark_references: list[Text]
    known_limitations: list[Text]


class AcquisitionDates(Record):
    start: AwareDatetime | None = None
    end: AwareDatetime | None = None
    description: Text

    @model_validator(mode="after")
    def ordered(self) -> Self:
        if self.start is not None and self.end is not None and self.start > self.end:
            raise ValueError("acquisition start must precede end")
        return self


class GeographicCoverage(Record):
    description: Text
    crs: Text | None = None
    bounds: tuple[float, float, float, float] | None = None

    @model_validator(mode="after")
    def valid_bounds(self) -> Self:
        if self.bounds is not None:
            left, bottom, right, top = self.bounds
            if self.crs is None or left >= right or bottom >= top:
                raise ValueError("bounds need a CRS and ordered left,bottom,right,top coordinates")
        return self


class SpatialResolution(Record):
    x: Annotated[float, Field(gt=0)]
    y: Annotated[float, Field(gt=0)]
    unit: Text
    description: Text


class DatasetMetadata(Record):
    schema_version: Literal["1.0"]
    identifier: Text
    version: Text
    source_url: Annotated[str, Field(pattern=r"^https?://[^\s]+$")]
    license: Text
    sensor: Text
    acquisition_dates: AcquisitionDates
    geographic_coverage: GeographicCoverage
    bands: Annotated[list[Text], Field(min_length=1)]
    spatial_resolution: SpatialResolution | None
    label_type: Literal["classification", "segmentation", "thermal_anomaly", "temporal", "mixed"]
    label_generation_methodology: Text
    split_methodology: Text
    known_limitations: list[Text]
    citations: list[Text]


Nonnegative = Annotated[float, Field(ge=0)]


class Threads(Record):
    intra_op: Positive | None = None
    inter_op: Positive | None = None
    environment: dict[str, str] = Field(default_factory=dict)


class Energy(Record):
    value: Nonnegative
    unit: Literal["J", "Wh"]
    source: Text
    kind: Literal["measured", "estimated"]
    methodology: Text
    boundaries: Text


class BenchmarkMetadata(Record):
    schema_version: Literal["1.0"]
    model_identifier: Text
    model_name: Text | None = None
    model_version: Text
    artifact_sha256: Checksum
    hardware_identifier: Text
    cpu_architecture: Text
    cpu_model: Text
    gpu: Text | None
    available_memory_bytes: Positive | None
    operating_system: Text
    backend: Text
    backend_version: Text
    precision: Precision
    input_shape: Annotated[list[Positive], Field(min_length=1)]
    input_layout: Text = "NCHW"
    batch_axis: int | None = Field(default=0, ge=0)
    batch_size: Positive
    threads: Threads
    warmup_iterations: int = Field(ge=0, strict=True)
    measured_iterations: Positive
    mean_latency_ms: Nonnegative | None = None
    median_latency_ms: Nonnegative | None = None
    p95_latency_ms: Nonnegative | None = None
    throughput_samples_per_second: Nonnegative | None = None
    peak_process_memory_bytes: Positive | None = None
    accelerator_memory_bytes: Positive | None = None
    cpu_utilization_percent: Annotated[float, Field(ge=0, le=100)] | None = None
    accelerator_utilization_percent: Annotated[float, Field(ge=0, le=100)] | None = None
    mean_power_watts: Nonnegative | None = None
    energy: Energy | None = None
    methodology: Text
    timestamp: AwareDatetime

    @model_validator(mode="after")
    def consistent_batch(self) -> Self:
        if self.batch_axis is None:
            if self.batch_size != 1:
                raise ValueError("unbatched inputs require batch_size=1")
        elif (
            self.batch_axis >= len(self.input_shape)
            or self.input_shape[self.batch_axis] != self.batch_size
        ):
            raise ValueError("input_shape uses a leading batch dimension matching batch_size")
        if (
            self.median_latency_ms is not None
            and self.p95_latency_ms is not None
            and self.p95_latency_ms < self.median_latency_ms
        ):
            raise ValueError("P95 must be at least the median latency")
        return self
