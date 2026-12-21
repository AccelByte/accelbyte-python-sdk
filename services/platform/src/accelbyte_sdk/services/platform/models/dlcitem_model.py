# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformreward_model import PlatformReward


@dataclass(kw_only=True)
class DLCItem:
    """DLC item configuration defining reward mappings and update behavior for a single DLC entry."""

    auto_update: bool | None = None
    """Whether entitlements automatically update when the DLC updates. Defaults to false when omitted."""
    enable_revocation: bool | None = None
    """Whether to revoke entitlements when autoUpdate activates. Defaults to false when omitted."""
    id_: str | None = None
    """Dlc id"""
    rewards: list[PlatformReward] | None = None
    """Reward list"""
    rvn: int | None = None
    """Revision number for optimistic concurrency control."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DLCItem":
        return cls(
            auto_update=d.get("autoUpdate"),
            enable_revocation=d.get("enableRevocation"),
            id_=d.get("id"),
            rewards=[PlatformReward.from_dict(x) for x in d.get("rewards") or []],
            rvn=d.get("rvn"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_update is not None:
            out["autoUpdate"] = self.auto_update
        if self.enable_revocation is not None:
            out["enableRevocation"] = self.enable_revocation
        if self.id_ is not None:
            out["id"] = self.id_
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.rvn is not None:
            out["rvn"] = self.rvn
        return out
