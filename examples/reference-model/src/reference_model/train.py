"""Minimal deterministic full-batch gradient descent."""

import numpy as np

from reference_model.dataset import generate
from reference_model.model import TinyClassifier


def train(
    seed: int = 7, samples: int = 64, steps: int = 100, learning_rate: float = 0.5
) -> TinyClassifier:
    if steps < 1 or not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("steps and learning_rate must be positive")
    image, labels = generate(samples, seed)
    model = TinyClassifier()
    features = model.features(image)
    for _ in range(steps):
        error = model.predict(image) - labels
        model.weights -= learning_rate * (features.T @ error) / samples
        model.bias -= learning_rate * error.mean(axis=0)
    return model
