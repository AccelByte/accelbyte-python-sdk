# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGenerateContentUploadURLRequest:
    """Details for generating a pre-signed S3 upload URL for UGC content."""

    content_type: str | None = None
    """S3 content type"""
    file_extension: str | None = None
    """File extension of the content to upload (e.g. png, mp4)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGenerateContentUploadURLRequest":
        return cls(
            content_type=d.get("contentType"),
            file_extension=d.get("fileExtension"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        return out
