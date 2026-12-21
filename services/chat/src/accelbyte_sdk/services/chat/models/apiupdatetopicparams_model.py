# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIUpdateTopicParams:
    """Parameters for updating a group chat topic."""

    description: str
    """Updated description of the topic."""
    is_joinable: bool
    """Whether users can join this topic freely. Defaults to false when not specified."""
    name: str
    """Updated display name of the topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIUpdateTopicParams":
        return cls(
            description=d.get("description"),
            is_joinable=d.get("isJoinable"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        if self.name is not None:
            out["name"] = self.name
        return out
