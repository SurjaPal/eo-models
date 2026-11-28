"""Stable errors for metadata, tensor and local artifact validation."""


class EOModelsError(Exception):
    """Base foundation error."""


class MetadataError(EOModelsError, ValueError):
    """A serialized record is missing or invalid."""


class ArtifactError(EOModelsError, ValueError):
    """An artifact cannot be read or its checksum is invalid."""


class InputError(EOModelsError, ValueError):
    """A tensor disagrees with its declared input contract."""
