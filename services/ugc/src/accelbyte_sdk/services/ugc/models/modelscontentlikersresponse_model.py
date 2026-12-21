# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContentLikersResponse:
    """Record of a user who liked a content entry."""

    content_id: str
    """Unique identifier for the content."""
    created_time: str
    """Like timestamp in ISO 8601 (RFC 3339) format."""
    liked_by: str
    """Identifier of the user who liked the content."""
    namespace: str
    """Namespace the content belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentLikersResponse":
        return cls(
            content_id=d.get("contentId"),
            created_time=d.get("createdTime"),
            liked_by=d.get("likedBy"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_id is not None:
            out["contentId"] = self.content_id
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.liked_by is not None:
            out["likedBy"] = self.liked_by
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
