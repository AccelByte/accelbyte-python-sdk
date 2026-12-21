# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGenerateContentUploadURLResponse:
    """Response containing the pre-signed S3 upload URL for UGC content."""

    content_type: str | None = None
    """S3 content type"""
    file_extension: str | None = None
    """File extension of the content to upload (e.g. png, mp4)."""
    file_location: str
    """S3 file location"""
    url: str
    """Pre-signed URL for uploading the content file directly to S3."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGenerateContentUploadURLResponse":
        return cls(
            content_type=d.get("contentType"),
            file_extension=d.get("fileExtension"),
            file_location=d.get("fileLocation"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.file_location is not None:
            out["fileLocation"] = self.file_location
        if self.url is not None:
            out["url"] = self.url
        return out
