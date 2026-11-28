"""Streaming SHA-256 of trusted local files; no downloading or model registry."""

import hashlib
import hmac
import re
from pathlib import Path

from eo_models.core.exceptions import ArtifactError


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    try:
        with Path(path).open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as exc:
        raise ArtifactError(f"Cannot read artifact {path}: {exc}") from exc
    return digest.hexdigest()


def verify_artifact(path: str | Path, sha256: str) -> str:
    if re.fullmatch(r"[a-fA-F0-9]{64}", sha256) is None:
        raise ArtifactError("SHA-256 must contain exactly 64 hexadecimal characters")
    actual = sha256_file(path)
    if not hmac.compare_digest(actual, sha256.lower()):
        raise ArtifactError(f"SHA-256 mismatch for {path}: expected {sha256.lower()}, got {actual}")
    return actual
