# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContentLikeResponse:
    """Result of a like status update for a content entry."""

    content_id: str
    """Unique identifier for the content."""
    like_status: bool
    """Whether the user has liked this content entry."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentLikeResponse":
        return cls(
            content_id=d.get("contentId"),
            like_status=d.get("likeStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_id is not None:
            out["contentId"] = self.content_id
        if self.like_status is not None:
            out["likeStatus"] = self.like_status
        return out
