# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExpGrantHistoryInfo:
    """A DTO object for exp grant history details."""

    created_at: str
    """Acquired at"""
    grant_exp: int
    """Amount of experience points granted."""
    id_: str
    """Unique identifier for the experience grant record."""
    namespace: str
    """Namespace the experience grant belongs to."""
    season_id: str
    """Unique identifier for the season."""
    source: str | None = None
    """Source that triggered the experience grant."""
    tags: list[str] | None = None
    """Reason tags associated with the experience grant."""
    user_id: str
    """AccelByte user ID of the recipient."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExpGrantHistoryInfo":
        return cls(
            created_at=d.get("createdAt"),
            grant_exp=d.get("grantExp"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            season_id=d.get("seasonId"),
            source=d.get("source"),
            tags=d.get("tags", []),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.grant_exp is not None:
            out["grantExp"] = self.grant_exp
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.source is not None:
            out["source"] = self.source
        if self.tags is not None:
            out["tags"] = self.tags
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
