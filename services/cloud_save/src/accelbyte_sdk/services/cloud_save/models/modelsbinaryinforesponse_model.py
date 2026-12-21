# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBinaryInfoResponse:
    """Binary record metadata including the presigned download URL, file location, and version."""

    content_type: str
    """MIME content type for the binary file (e.g., `application/octet-stream`, `image/png`)."""
    created_at: str
    """Timestamp of record creation. Format: ISO 8601."""
    file_location: str
    """File location of the binary record"""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""
    url: str | None = None
    """URL for accessing the binary record"""
    version: int
    """Version of the binary file"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBinaryInfoResponse":
        return cls(
            content_type=d.get("content_type"),
            created_at=d.get("created_at"),
            file_location=d.get("file_location"),
            updated_at=d.get("updated_at"),
            url=d.get("url"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["content_type"] = self.content_type
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.file_location is not None:
            out["file_location"] = self.file_location
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        if self.url is not None:
            out["url"] = self.url
        if self.version is not None:
            out["version"] = self.version
        return out
