"""A three-feature logistic classifier; no framework or training imports for inference."""

import json
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt


class TinyClassifier:
    def __init__(self) -> None:
        self.weights = np.zeros((3, 1), np.float32)
        self.bias = np.zeros((1,), np.float32)

    @staticmethod
    def features(inputs: npt.NDArray[Any]) -> npt.NDArray[np.float32]:
        if (
            inputs.ndim != 4
            or inputs.shape[0] < 1
            or inputs.shape[1:] != (3, 8, 8)
            or inputs.dtype != np.float32
            or not np.isfinite(inputs).all()
        ):
            raise ValueError("Expected finite float32 NCHW [N,3,8,8] inputs")
        return inputs.mean(axis=(2, 3))

    def predict(self, inputs: npt.NDArray[Any]) -> npt.NDArray[np.float32]:
        logits = np.clip(self.features(inputs) @ self.weights + self.bias, -60, 60)
        return np.asarray(1 / (1 + np.exp(-logits)), dtype=np.float32)

    def save(self, path: str | Path) -> None:
        Path(path).write_text(
            json.dumps(
                {
                    "format": "tiny-logistic-v1",
                    "weights": self.weights.tolist(),
                    "bias": self.bias.tolist(),
                },
                allow_nan=False,
            )
            + "\n"
        )

    @classmethod
    def load(cls, path: str | Path) -> "TinyClassifier":
        data = json.loads(Path(path).read_text())
        if set(data) != {"format", "weights", "bias"} or data["format"] != "tiny-logistic-v1":
            raise ValueError("Unsupported model artifact")
        result = cls()
        result.weights = np.asarray(data["weights"], dtype=np.float32)
        result.bias = np.asarray(data["bias"], dtype=np.float32)
        if (
            result.weights.shape != (3, 1)
            or result.bias.shape != (1,)
            or not np.isfinite(result.weights).all()
            or not np.isfinite(result.bias).all()
        ):
            raise ValueError("Invalid parameter shapes or nonfinite weights")
        return result
