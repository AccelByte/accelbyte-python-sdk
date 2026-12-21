# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsscreenshotresponse_model import ModelsScreenshotResponse


@dataclass(kw_only=True)
class ModelsStagingContentResponse:
    """Details of a UGC content item in the staging queue, including its approval status and review note."""

    channel_id: str
    """Unique identifier for the channel the staged content belongs to."""
    created_time: str
    """Submission timestamp in ISO 8601 (RFC 3339) format."""
    custom_attributes: dict[str, Any] | None = None
    """Arbitrary key-value metadata attached to the staged content."""
    file_extension: str | None = None
    """File extension of the staged content (e.g. png, mp4)."""
    id_: str
    """Unique identifier for the staged content entry."""
    name: str
    """Display name of the staged content."""
    namespace: str
    """Namespace the staged content belongs to."""
    note: str | None = None
    """Note from the reviewer explaining the approval or rejection decision."""
    payload_url: str | None = None
    """List of signed download URLs for the staged content file."""
    screenshots: list[ModelsScreenshotResponse] | None = None
    """List of screenshots associated with the staged content."""
    status: str
    """Current review status of the staged content (e.g. PENDING, APPROVED, REJECTED)."""
    sub_type: str | None = None
    """Sub-category of the content type."""
    tags: list[str]
    """List of tags associated with the staged content."""
    type_: str | None = None
    """Top-level category of the content."""
    updated_time: str | None = None
    """Timestamp when the staged content was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID of the content submitter."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsStagingContentResponse":
        return cls(
            channel_id=d.get("channelId"),
            created_time=d.get("createdTime"),
            custom_attributes=d.get("customAttributes"),
            file_extension=d.get("fileExtension"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            note=d.get("note"),
            payload_url=d.get("payloadURL"),
            screenshots=[
                ModelsScreenshotResponse.from_dict(x)
                for x in d.get("screenshots") or []
            ],
            status=d.get("status"),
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
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.note is not None:
            out["note"] = self.note
        if self.payload_url is not None:
            out["payloadURL"] = self.payload_url
        if self.screenshots is not None:
            out["screenshots"] = [x.to_dict() for x in self.screenshots]
        if self.status is not None:
            out["status"] = self.status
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
