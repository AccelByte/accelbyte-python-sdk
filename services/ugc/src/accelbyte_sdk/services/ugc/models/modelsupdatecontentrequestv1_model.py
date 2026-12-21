# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspreviewmetadata_model import ModelsPreviewMetadata


@dataclass(kw_only=True)
class ModelsUpdateContentRequestV1:
    """Details for updating existing UGC content metadata and optional file replacement."""

    content_type: str
    """Content MIME type."""
    custom_attributes: dict[str, Any] | None = None
    """Arbitrary key-value metadata attached to the content."""
    file_extension: str
    """File extension of the content (e.g. png, mp4)."""
    name: str
    """New display name for the content."""
    payload: str
    """Storage path of the new content file, if replacing the existing one."""
    preview: str
    """Preview is legacy code, please use Screenshot instead"""
    preview_metadata: ModelsPreviewMetadata | None = None
    sub_type: str
    """Sub-category of the content type."""
    tags: list[str]
    """List of tags associated with the content."""
    type_: str
    """Top-level category of the content."""
    update_content_file: bool
    """Whether to replace the existing content file. Set to true to upload a new file."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateContentRequestV1":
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
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        if self.update_content_file is not None:
            out["updateContentFile"] = self.update_content_file
        return out
