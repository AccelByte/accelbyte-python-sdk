# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBinaryRecordRequest:
    """Request body for updating binary record metadata after upload."""

    content_type: str
    """MIME content type for the binary file (e.g., `application/octet-stream`, `image/png`)."""
    file_location: str
    """File location of the binary record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBinaryRecordRequest":
        return cls(
            content_type=d.get("content_type"),
            file_location=d.get("file_location"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["content_type"] = self.content_type
        if self.file_location is not None:
            out["file_location"] = self.file_location
        return out
