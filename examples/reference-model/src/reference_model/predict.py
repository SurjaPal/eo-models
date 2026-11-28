"""Inference-only API: this module does not import training or optional frameworks."""

from pathlib import Path

import numpy as np
import numpy.typing as npt

from reference_model.model import TinyClassifier


def predict(artifact: str | Path, inputs: npt.NDArray[np.float32]) -> npt.NDArray[np.float32]:
    return TinyClassifier.load(artifact).predict(inputs)
