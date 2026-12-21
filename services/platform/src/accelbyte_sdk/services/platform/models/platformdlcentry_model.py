# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformDLCEntry:
    """Mapping between a platform DLC identifier and an AccelByte item."""

    platform: str | None = None
    """Platform: PSN, STEAM, XBOX, EPICGAMES, OCULUS"""
    platform_dlc_id_map: dict[str, str] | None = None
    """Key is platform product id, value is dlc id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformDLCEntry":
        return cls(
            platform=d.get("platform"),
            platform_dlc_id_map=d.get("platformDlcIdMap"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform is not None:
            out["platform"] = self.platform
        if self.platform_dlc_id_map is not None:
            out["platformDlcIdMap"] = self.platform_dlc_id_map
        return out
