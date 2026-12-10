"""Backward-compatible re-export. Canonical location: pyrec.models.artifacts"""
from pyrec.models.artifacts import (  # noqa: F401
    FORMAT,
    MAX_FILE_BYTES,
    write_artifact,
    validate_artifact,
    read_artifact,
    trajectory_tree,
)
