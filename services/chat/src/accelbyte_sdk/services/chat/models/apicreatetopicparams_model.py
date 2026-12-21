# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APICreateTopicParams:
    """Parameters for creating a group chat topic."""

    admins: list[str]
    """List of user IDs to assign as topic admins."""
    description: str
    """Human-readable description of the topic."""
    is_channel: bool
    """Whether this topic is a channel rather than a direct group. Defaults to false when not specified."""
    is_joinable: bool
    """Whether users can join this topic freely. Defaults to false when not specified."""
    members: list[str]
    """List of user IDs to add as initial members."""
    name: str
    """Display name of the topic."""
    shard_limit: int | None = None
    """Maximum shards for this topic."""
    type_: str
    """Topic type. Valid values: PERSONAL, GROUP."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APICreateTopicParams":
        return cls(
            admins=d.get("admins", []),
            description=d.get("description"),
            is_channel=d.get("isChannel"),
            is_joinable=d.get("isJoinable"),
            members=d.get("members", []),
            name=d.get("name"),
            shard_limit=d.get("shardLimit"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.admins is not None:
            out["admins"] = self.admins
        if self.description is not None:
            out["description"] = self.description
        if self.is_channel is not None:
            out["isChannel"] = self.is_channel
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        if self.members is not None:
            out["members"] = self.members
        if self.name is not None:
            out["name"] = self.name
        if self.shard_limit is not None:
            out["shardLimit"] = self.shard_limit
        if self.type_ is not None:
            out["type"] = self.type_
        return out
