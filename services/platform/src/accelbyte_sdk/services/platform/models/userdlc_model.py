# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dlcrecord_model import DLCRecord


@dataclass(kw_only=True)
class UserDLC:
    """DLC ownership record for a user, including platform and revision details."""

    created_at: str | None = None
    """Timestamp when the DLC record was created. Format: ISO 8601."""
    dlcs: list[DLCRecord] | None = None
    """List of DLC items associated with the user."""
    id_: str | None = None
    """Unique identifier for the user DLC record."""
    namespace: str | None = None
    """Game namespace."""
    platform: str | None = None
    """Platform from which the user acquired the DLC."""
    rvn: int | None = None
    """Revision number of the DLC record."""
    updated_at: str | None = None
    """Timestamp when the DLC record was last updated. Format: ISO 8601."""
    user_id: str | None = None
    """AccelByte user ID of the DLC owner."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserDLC":
        return cls(
            created_at=d.get("createdAt"),
            dlcs=[DLCRecord.from_dict(x) for x in d.get("dlcs") or []],
            id_=d.get("id"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            rvn=d.get("rvn"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dlcs is not None:
            out["dlcs"] = [x.to_dict() for x in self.dlcs]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.rvn is not None:
            out["rvn"] = self.rvn
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
