# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspayloadurl_model import ModelsPayloadURL
from .modelspreviewurl_model import ModelsPreviewURL


@dataclass(kw_only=True)
class ModelsCreateContentResponseV1:
    """Response returned after successfully creating UGC content, including identifiers, metadata, and download URLs."""

    channel_id: str
    """Unique identifier for the channel the content belongs to."""
    content_status: str | None = None
    """Publication status of the content."""
    content_type: str | None = None
    """Content MIME type."""
    created_time: str
    """Creation timestamp in ISO 8601 (RFC 3339) format."""
    creator_name: str
    """Deprecated. The creator name is no longer populated."""
    custom_attributes: dict[str, Any] | None = None
    """Arbitrary key-value metadata attached to the content."""
    file_extension: str
    """File extension of the content (e.g. png, mp4)."""
    id_: str
    """Unique identifier for the content."""
    is_hidden: bool
    """Hides the content entry from public listings when true. Defaults to false."""
    is_official: bool
    """Whether an administrator has marked the content as official. Defaults to false."""
    name: str
    """Display name of the content."""
    namespace: str
    """Namespace the content belongs to."""
    parent_namespace: str
    """Parent namespace of the content, used in cross-namespace scenarios."""
    payload_url: list[ModelsPayloadURL] | None = None
    """List of signed download URLs for the content file."""
    preview: str
    """Preview is legacy code, please use Screenshot instead"""
    preview_url: list[ModelsPreviewURL] | None = None
    """List of signed URLs for downloading the content preview."""
    share_code: str
    """ShareCode will be empty if content is under review"""
    sub_type: str
    """Sub-category of the content type."""
    tags: list[str]
    """List of tags associated with the content."""
    type_: str
    """Top-level category of the content."""
    updated_time: str
    """Timestamp when the content was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID of the content creator."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateContentResponseV1":
        return cls(
            channel_id=d.get("channelId"),
            content_status=d.get("contentStatus"),
            content_type=d.get("contentType"),
            created_time=d.get("createdTime"),
            creator_name=d.get("creatorName"),
            custom_attributes=d.get("customAttributes"),
            file_extension=d.get("fileExtension"),
            id_=d.get("id"),
            is_hidden=d.get("isHidden"),
            is_official=d.get("isOfficial"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            payload_url=[
                ModelsPayloadURL.from_dict(x) for x in d.get("payloadURL") or []
            ],
            preview=d.get("preview"),
            preview_url=[
                ModelsPreviewURL.from_dict(x) for x in d.get("previewURL") or []
            ],
            share_code=d.get("shareCode"),
            sub_type=d.get("subType"),
            tags=d.get("tags", []),
            type_=d.get("type"),
            updated_time=d.get("updatedTime"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.channel_id is not None:
            out["channelId"] = self.channel_id
        if self.content_status is not None:
            out["contentStatus"] = self.content_status
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.creator_name is not None:
            out["creatorName"] = self.creator_name
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.is_official is not None:
            out["isOfficial"] = self.is_official
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.payload_url is not None:
            out["payloadURL"] = [x.to_dict() for x in self.payload_url]
        if self.preview is not None:
            out["preview"] = self.preview
        if self.preview_url is not None:
            out["previewURL"] = [x.to_dict() for x in self.preview_url]
        if self.share_code is not None:
            out["shareCode"] = self.share_code
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_time is not None:
            out["updatedTime"] = self.updated_time
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
