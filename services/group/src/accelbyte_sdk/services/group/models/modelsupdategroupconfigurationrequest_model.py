# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateGroupConfigurationRequest:
    """Request body for updating an existing group configuration."""

    description: str
    """Updated human-readable description of the group configuration."""
    group_max_member: int
    """Updated maximum number of members a group can have when using this configuration."""
    name: str
    """Updated display name for this group configuration template."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateGroupConfigurationRequest":
        return cls(
            description=d.get("description"),
            group_max_member=d.get("groupMaxMember"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.group_max_member is not None:
            out["groupMaxMember"] = self.group_max_member
        if self.name is not None:
            out["name"] = self.name
        return out
