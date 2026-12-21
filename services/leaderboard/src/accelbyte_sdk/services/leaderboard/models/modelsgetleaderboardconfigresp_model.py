# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetLeaderboardConfigResp:
    """Full leaderboard configuration details including schedule, scoring, and cycle settings (v3)."""

    all_time: bool
    """Whether the leaderboard tracks all-time rankings."""
    created_at: str
    """Creation timestamp for the leaderboard configuration. Format: ISO 8601."""
    cycle_ids: list[str]
    """IDs of ranking cycles associated with this leaderboard."""
    cycle_metadata: dict[str, Any] | None = None
    deleted_at: str | None = None
    """Deletion timestamp for the leaderboard. Null if the leaderboard has not been soft-deleted. Format: ISO 8601."""
    descending: bool
    """Whether the leaderboard sorts rankings in descending order (highest score first)."""
    description: str | None = None
    enable_server_hidden_filter: bool
    """flag to enable server-side filtering for hidden user"""
    icon_url: str | None = None
    """URL of the leaderboard icon image."""
    is_deleted: bool
    """Whether the leaderboard has been soft-deleted."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    name: str
    """Display name of the leaderboard."""
    stat_code: str
    """Stat code used to compute leaderboard rankings."""
    updated_at: str
    """Timestamp when the leaderboard configuration was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetLeaderboardConfigResp":
        return cls(
            all_time=d.get("allTime"),
            created_at=d.get("createdAt"),
            cycle_ids=d.get("cycleIds", []),
            cycle_metadata=d.get("cycleMetadata"),
            deleted_at=d.get("deletedAt"),
            descending=d.get("descending"),
            description=d.get("description"),
            enable_server_hidden_filter=d.get("enableServerHiddenFilter"),
            icon_url=d.get("iconURL"),
            is_deleted=d.get("isDeleted"),
            leaderboard_code=d.get("leaderboardCode"),
            name=d.get("name"),
            stat_code=d.get("statCode"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.all_time is not None:
            out["allTime"] = self.all_time
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.cycle_ids is not None:
            out["cycleIds"] = self.cycle_ids
        if self.cycle_metadata is not None:
            out["cycleMetadata"] = self.cycle_metadata
        if self.deleted_at is not None:
            out["deletedAt"] = self.deleted_at
        if self.descending is not None:
            out["descending"] = self.descending
        if self.description is not None:
            out["description"] = self.description
        if self.enable_server_hidden_filter is not None:
            out["enableServerHiddenFilter"] = self.enable_server_hidden_filter
        if self.icon_url is not None:
            out["iconURL"] = self.icon_url
        if self.is_deleted is not None:
            out["isDeleted"] = self.is_deleted
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.name is not None:
            out["name"] = self.name
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
