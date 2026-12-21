# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformreward_model import PlatformReward


@dataclass(kw_only=True)
class DLCItemConfigHistoryInfo:
    """Historical snapshot of a DLC item configuration at a specific point in time."""

    auto_update: bool | None = None
    """Whether entitlements automatically updated when the DLC changed in this revision."""
    created_at: str | None = None
    """Timestamp when this history record was created. Format: ISO 8601."""
    dlc_id: str | None = None
    """Unique identifier of the DLC item this history record belongs to."""
    enable_revocation: bool | None = None
    """Whether entitlement revocation applied in this configuration revision."""
    id_: str | None = None
    """Unique identifier for this history record."""
    namespace: str | None = None
    """Game namespace"""
    rewards: list[PlatformReward] | None = None
    """Reward mapping snapshot for this configuration revision."""
    rvn: int | None = None
    """Revision number of the configuration at the time of this snapshot."""
    updated_at: str | None = None
    """Timestamp when this history record was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DLCItemConfigHistoryInfo":
        return cls(
            auto_update=d.get("autoUpdate"),
            created_at=d.get("createdAt"),
            dlc_id=d.get("dlcId"),
            enable_revocation=d.get("enableRevocation"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            rewards=[PlatformReward.from_dict(x) for x in d.get("rewards") or []],
            rvn=d.get("rvn"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_update is not None:
            out["autoUpdate"] = self.auto_update
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dlc_id is not None:
            out["dlcId"] = self.dlc_id
        if self.enable_revocation is not None:
            out["enableRevocation"] = self.enable_revocation
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.rvn is not None:
            out["rvn"] = self.rvn
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
