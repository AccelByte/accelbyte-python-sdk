# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsScreenshotResponse:
    """Metadata and download URL for a single content screenshot."""

    content_type: str | None = None
    """MIME format of the screenshot."""
    description: str
    """User-provided text describing the screenshot."""
    file_extension: str
    """File extension of the screenshot (e.g. png, jpg)."""
    screenshot_id: str
    """Unique identifier for the screenshot."""
    source: str
    """Storage source identifier for the screenshot file."""
    url: str
    """Signed URL for downloading the screenshot."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsScreenshotResponse":
        return cls(
            content_type=d.get("contentType"),
            description=d.get("description"),
            file_extension=d.get("fileExtension"),
            screenshot_id=d.get("screenshotId"),
            source=d.get("source"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.description is not None:
            out["description"] = self.description
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.screenshot_id is not None:
            out["screenshotId"] = self.screenshot_id
        if self.source is not None:
            out["source"] = self.source
        if self.url is not None:
            out["url"] = self.url
        return out
