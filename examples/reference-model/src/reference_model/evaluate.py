"""Toy held-out accuracy and cross-entropy; never a wildfire evaluation."""

import numpy as np

from reference_model.dataset import generate
from reference_model.model import TinyClassifier


def evaluate(model: TinyClassifier, seed: int = 8, samples: int = 32) -> dict[str, float]:
    images, labels = generate(samples, seed)
    probabilities = np.clip(model.predict(images), 1e-7, 1 - 1e-7)
    return {
        "synthetic_accuracy": float(((probabilities >= 0.5) == labels).mean()),
        "synthetic_cross_entropy": float(
            -np.mean(labels * np.log(probabilities) + (1 - labels) * np.log(1 - probabilities))
        ),
    }
