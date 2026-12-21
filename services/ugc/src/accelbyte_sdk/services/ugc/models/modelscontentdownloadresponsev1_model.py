# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscreatorfollowstate_model import ModelsCreatorFollowState
from .modelslikestate_model import ModelsLikeState
from .modelspayloadurl_model import ModelsPayloadURL
from .modelspreviewurl_model import ModelsPreviewURL
from .modelsscreenshotresponse_model import ModelsScreenshotResponse


@dataclass(kw_only=True)
class ModelsContentDownloadResponseV1:
    """Content entry details including download and metadata information."""

    channel_id: str
    """Unique identifier for the channel."""
    created_time: str
    """Creation timestamp in ISO 8601 (RFC 3339) format."""
    creator_follow_state: ModelsCreatorFollowState
    creator_name: str
    """Deprecated. The creator name is no longer populated."""
    custom_attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the content entry."""
    download_count: int
    """Total number of downloads for the content entry."""
    file_extension: str
    """File extension of the content file."""
    groups: list[str] | None = None
    """List of groups this content belongs to."""
    id_: str
    """Unique identifier for the content."""
    is_hidden: bool
    """Hides the content entry from public listings when true."""
    is_official: bool
    """Whether the content is official."""
    like_count: int
    """Number of likes the content has received."""
    like_state: ModelsLikeState | None = None
    name: str
    """Display name of the content entry."""
    namespace: str
    """Namespace the content belongs to."""
    payload: str | None = None
    """Extended metadata or custom attributes for the content entry."""
    payload_url: list[ModelsPayloadURL] | None = None
    """List of download URLs for the content file."""
    preview_url: list[ModelsPreviewURL] | None = None
    """List of preview image URLs."""
    screenshots: list[ModelsScreenshotResponse] | None = None
    """List of screenshots for the content entry."""
    share_code: str
    """Share code for the content entry."""
    sub_type: str
    """Sub-type classification of the content."""
    tags: list[str]
    """List of tags associated with the content entry."""
    type_: str
    """Type classification of the content."""
    updated_time: str
    """Timestamp when the content was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID of the content creator."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentDownloadResponseV1":
        return cls(
            channel_id=d.get("channelId"),
            created_time=d.get("createdTime"),
            creator_follow_state=ModelsCreatorFollowState.from_dict(
                d["creatorFollowState"]
            )
            if d.get("creatorFollowState")
            else None,
            creator_name=d.get("creatorName"),
            custom_attributes=d.get("customAttributes"),
            download_count=d.get("downloadCount"),
            file_extension=d.get("fileExtension"),
            groups=d.get("groups", []),
            id_=d.get("id"),
            is_hidden=d.get("isHidden"),
            is_official=d.get("isOfficial"),
            like_count=d.get("likeCount"),
            like_state=ModelsLikeState.from_dict(d["likeState"])
            if d.get("likeState")
            else None,
            name=d.get("name"),
            namespace=d.get("namespace"),
            payload=d.get("payload"),
            payload_url=[
                ModelsPayloadURL.from_dict(x) for x in d.get("payloadURL") or []
            ],
            preview_url=[
                ModelsPreviewURL.from_dict(x) for x in d.get("previewURL") or []
            ],
            screenshots=[
                ModelsScreenshotResponse.from_dict(x)
                for x in d.get("screenshots") or []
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
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.creator_follow_state is not None:
            out["creatorFollowState"] = self.creator_follow_state.to_dict()
        if self.creator_name is not None:
            out["creatorName"] = self.creator_name
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.download_count is not None:
            out["downloadCount"] = self.download_count
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.groups is not None:
            out["groups"] = self.groups
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.is_official is not None:
            out["isOfficial"] = self.is_official
        if self.like_count is not None:
            out["likeCount"] = self.like_count
        if self.like_state is not None:
            out["likeState"] = self.like_state.to_dict()
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payload is not None:
            out["payload"] = self.payload
        if self.payload_url is not None:
            out["payloadURL"] = [x.to_dict() for x in self.payload_url]
        if self.preview_url is not None:
            out["previewURL"] = [x.to_dict() for x in self.preview_url]
        if self.screenshots is not None:
            out["screenshots"] = [x.to_dict() for x in self.screenshots]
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
