# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUploadBinaryRecordResponse:
    """Response after initiating a binary record upload, containing the presigned upload URL."""

    content_type: str
    """MIME type for the upload request (e.g., `application/octet-stream`, `image/png`)."""
    file_location: str
    """File location of the binary record"""
    url: str
    """URL for accessing the binary record"""
    version: int
    """Version of the binary file"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUploadBinaryRecordResponse":
        return cls(
            content_type=d.get("content_type"),
            file_location=d.get("file_location"),
            url=d.get("url"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["content_type"] = self.content_type
        if self.file_location is not None:
            out["file_location"] = self.file_location
        if self.url is not None:
            out["url"] = self.url
        if self.version is not None:
            out["version"] = self.version
        return out
