# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspreviewmetadata_model import ModelsPreviewMetadata


@dataclass(kw_only=True)
class ModelsAdminUpdateContentRequestV1:
    """Content update parameters for admin-managed entries."""

    content_type: str
    """Content MIME type."""
    custom_attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the content entry."""
    file_extension: str
    """File extension of the content file."""
    name: str
    """Display name of the content entry."""
    payload: str
    """Extended metadata or custom attributes for the content entry."""
    preview: str
    """Preview is legacy code, please use Screenshot instead"""
    preview_metadata: ModelsPreviewMetadata | None = None
    share_code: str | None = None
    """Share code for the content entry."""
    sub_type: str
    """Sub-type classification of the content."""
    tags: list[str]
    """List of tags associated with the content entry."""
    type_: str
    """Type classification of the content."""
    update_content_file: bool
    """Whether to update the content file when modifying the entry. Defaults to false when not specified."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminUpdateContentRequestV1":
        return cls(
            content_type=d.get("contentType"),
            custom_attributes=d.get("customAttributes"),
            file_extension=d.get("fileExtension"),
            name=d.get("name"),
            payload=d.get("payload"),
            preview=d.get("preview"),
            preview_metadata=ModelsPreviewMetadata.from_dict(d["previewMetadata"])
            if d.get("previewMetadata")
            else None,
            share_code=d.get("shareCode"),
            sub_type=d.get("subType"),
            tags=d.get("tags", []),
            type_=d.get("type"),
            update_content_file=d.get("updateContentFile"),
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
        if self.payload is not None:
            out["payload"] = self.payload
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
        if self.update_content_file is not None:
            out["updateContentFile"] = self.update_content_file
        return out
