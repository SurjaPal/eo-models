"""Deterministic NCHW toy imagery; class shifts are synthetic, not fire spectra."""

import numpy as np
import numpy.typing as npt


def generate(
    size: int = 64, seed: int = 7
) -> tuple[npt.NDArray[np.float32], npt.NDArray[np.float32]]:
    if size < 2 or seed < 0:
        raise ValueError("size must be >=2 and seed nonnegative")
    rng = np.random.default_rng(seed)
    labels = (np.arange(size) % 2).astype(np.float32).reshape(-1, 1)
    noise = rng.normal(0, 0.2, (size, 3, 8, 8)).astype(np.float32)
    return noise + (2 * labels - 1).reshape(-1, 1, 1, 1) * np.float32(0.8), labels
