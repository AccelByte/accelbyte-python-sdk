# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FileUploadURLInfo:
    """Pre-signed upload URL with content type and HTTP method for uploading a file."""

    access_url: str | None = None
    """URL for accessing file"""
    content_type: str | None = None
    """File content-type"""
    method: str | None = None
    """HTTP method for uploading file"""
    url: str | None = None
    """URL for uploading file (S3 presigned URL)"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FileUploadURLInfo":
        return cls(
            access_url=d.get("accessUrl"),
            content_type=d.get("contentType"),
            method=d.get("method"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.access_url is not None:
            out["accessUrl"] = self.access_url
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.method is not None:
            out["method"] = self.method
        if self.url is not None:
            out["url"] = self.url
        return out
