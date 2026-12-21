# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DLCConfigRewardShortInfo:
    """Short summary of a DLC platform's reward mapping configuration."""

    data: dict[str, str] | None = None
    """Reward map, key is third-party platform DLC id, value is specific item sets"""
    dlc_type: str | None = None
    """DLC platform type. Valid values: EPICGAMES, OCULUS, PSN, STEAM, XBOX."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DLCConfigRewardShortInfo":
        return cls(
            data=d.get("data"),
            dlc_type=d.get("dlcType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        if self.dlc_type is not None:
            out["dlcType"] = self.dlc_type
        return out
