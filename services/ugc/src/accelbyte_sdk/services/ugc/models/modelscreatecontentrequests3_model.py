# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspreviewmetadata_model import ModelsPreviewMetadata


@dataclass(kw_only=True)
class ModelsCreateContentRequestS3:
    """Details for creating UGC content via S3 direct upload, including metadata and optional categorisation."""

    content_type: str | None = None
    """Content MIME type."""
    custom_attributes: dict[str, Any] | None = None
    """Arbitrary key-value metadata attached to the content."""
    file_extension: str | None = None
    """File extension of the uploaded content (e.g. png, mp4)."""
    name: str
    """Display name of the content."""
    preview: str
    """Preview is legacy code, please use Screenshot instead"""
    preview_metadata: ModelsPreviewMetadata | None = None
    share_code: str | None = None
    """Short alphanumeric code used to share the content with other users."""
    sub_type: str
    """Sub-category of the content type."""
    tags: list[str]
    """List of tags associated with the content."""
    type_: str
    """Top-level category of the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateContentRequestS3":
        return cls(
            content_type=d.get("contentType"),
            custom_attributes=d.get("customAttributes"),
            file_extension=d.get("fileExtension"),
            name=d.get("name"),
            preview=d.get("preview"),
            preview_metadata=ModelsPreviewMetadata.from_dict(d["previewMetadata"])
            if d.get("previewMetadata")
            else None,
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
        if self.preview is not None:
            out["preview"] = self.preview
        if self.preview_metadata is not None:
            out["previewMetadata"] = self.preview_metadata.to_dict()
        if self.share_code is not None:
            out["shareCode"] = self.share_code
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        return out
