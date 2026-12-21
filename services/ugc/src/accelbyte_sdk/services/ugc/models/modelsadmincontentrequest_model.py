# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAdminContentRequest:
    """Content creation parameters for admin-managed entries in the V2 format."""

    content_type: str | None = None
    """S3 content type"""
    custom_attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the content entry."""
    file_extension: str | None = None
    """File extension of the content file, such as png or mp4."""
    name: str
    """Display name of the content entry."""
    share_code: str | None = None
    """Share code for the content entry."""
    sub_type: str | None = None
    """Sub-type classification of the content."""
    tags: list[str] | None = None
    """List of tags associated with the content entry."""
    type_: str | None = None
    """Type classification of the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminContentRequest":
        return cls(
            content_type=d.get("contentType"),
            custom_attributes=d.get("customAttributes"),
            file_extension=d.get("fileExtension"),
            name=d.get("name"),
            share_code=d.get("shareCode"),
            sub_type=d.get("subType"),
            tags=d.get("tags", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.name is not None:
            out["name"] = self.name
        if self.share_code is not None:
            out["shareCode"] = self.share_code
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        return out
