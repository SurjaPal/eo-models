"""Optional structural interfaces, not a mandatory centralized framework."""

from pathlib import Path
from typing import Any, Protocol

import numpy as np
import numpy.typing as npt

from eo_models.core.exceptions import InputError
from eo_models.core.metadata import InputSpec, ModelMetadata


class EOModel(Protocol):
    metadata: ModelMetadata

    def load(self, artifact: str | Path) -> None:
        """Load this contribution's artifact."""

    def predict(self, inputs: npt.NDArray[Any]) -> dict[str, npt.NDArray[Any]]:
        """Return named outputs documented by metadata."""


class InferenceBackend(Protocol):
    backend_id: str
    device: str
    supported_precisions: tuple[str, ...]

    def load(self, artifact: str | Path) -> None:
        """Load framework-specific resources."""

    def unload(self) -> None:
        """Release owned resources, idempotently."""

    def predict(self, inputs: npt.NDArray[Any]) -> dict[str, npt.NDArray[Any]]:
        """Run inference independently of training."""


def validate_input(inputs: npt.NDArray[Any], spec: InputSpec) -> None:
    """Check tensor structure; callers remain responsible for bands, layout and nodata."""
    if not isinstance(inputs, np.ndarray) or np.ma.isMaskedArray(inputs):
        raise InputError("Expected an unmasked NumPy array; handle nodata explicitly")
    if inputs.dtype != np.dtype(spec.dtype):
        raise InputError(f"Expected dtype {spec.dtype}, got {inputs.dtype}")
    if inputs.ndim != len(spec.shape) or any(
        actual <= 0 or (expected is not None and actual != expected)
        for actual, expected in zip(inputs.shape, spec.shape, strict=False)
    ):
        raise InputError(f"Expected shape {spec.shape}, got {inputs.shape}")
    if not np.isfinite(inputs).all():
        raise InputError("Inputs must be finite; handle nodata before inference")
