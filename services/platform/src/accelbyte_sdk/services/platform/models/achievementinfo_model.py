# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AchievementInfo:
    """Achievement information linked to an item or entitlement."""

    id_: str | None = None
    """Achievement id"""
    name: str | None = None
    """Achievement display name"""
    progress_state: str | None = None
    """Achievement progress"""
    progression: dict[str, Any] | None = None
    """Achievement progression"""
    service_config_id: str | None = None
    """Unique identifier for the service configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AchievementInfo":
        return cls(
            id_=d.get("id"),
            name=d.get("name"),
            progress_state=d.get("progressState"),
            progression=d.get("progression"),
            service_config_id=d.get("serviceConfigId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.progress_state is not None:
            out["progressState"] = self.progress_state
        if self.progression is not None:
            out["progression"] = self.progression
        if self.service_config_id is not None:
            out["serviceConfigId"] = self.service_config_id
        return out
