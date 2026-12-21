# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRoleOverrideStatsUpdateRequest:
    """Request to toggle a role override on or off."""

    active: bool
    """Whether the override should be active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleOverrideStatsUpdateRequest":
        return cls(
            active=d.get("active"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        return out
