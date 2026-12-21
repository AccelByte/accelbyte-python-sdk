# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateScreenshotRequestItem:
    """A single screenshot entry for upload, including file metadata and an optional caption."""

    content_type: str | None = None
    """MIME format of the screenshot."""
    description: str
    """Optional caption or description for the screenshot."""
    file_extension: str
    """File extension of the screenshot (e.g. png, jpg)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateScreenshotRequestItem":
        return cls(
            content_type=d.get("contentType"),
            description=d.get("description"),
            file_extension=d.get("fileExtension"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.description is not None:
            out["description"] = self.description
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        return out
