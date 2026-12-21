# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsupdategrouprequestv1customattributes_model import (
    ModelsUpdateGroupRequestV1CustomAttributes,
)


@dataclass(kw_only=True)
class ModelsUpdateGroupRequest:
    """Request body for updating group details."""

    custom_attributes: Any
    group_description: str
    """Updated human-readable description of the group."""
    group_icon: str
    """Updated URL or path to the group's icon image."""
    group_name: str
    """Updated display name of the group."""
    group_region: str
    """Updated region where the group operates."""
    group_type: str
    """Updated access type of the group. Valid values: OPEN, PRIVATE, PUBLIC."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateGroupRequest":
        return cls(
            custom_attributes=ModelsUpdateGroupRequestV1CustomAttributes.from_dict(
                d.get("customAttributes")
            ),
            group_description=d.get("groupDescription"),
            group_icon=d.get("groupIcon"),
            group_name=d.get("groupName"),
            group_region=d.get("groupRegion"),
            group_type=d.get("groupType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = (
                self.custom_attributes.to_dict()
                if hasattr(self.custom_attributes, "to_dict")
                else self.custom_attributes
            )
        if self.group_description is not None:
            out["groupDescription"] = self.group_description
        if self.group_icon is not None:
            out["groupIcon"] = self.group_icon
        if self.group_name is not None:
            out["groupName"] = self.group_name
        if self.group_region is not None:
            out["groupRegion"] = self.group_region
        if self.group_type is not None:
            out["groupType"] = self.group_type
        return out
