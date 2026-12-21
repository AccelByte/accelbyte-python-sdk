# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StoreBackupInfo:
    """Backup record for a store, including auto-backup status and store identifier."""

    auto_backup: bool
    """Whether this backup was created automatically."""
    created_at: str
    """Backup created time"""
    id_: str
    """Backup id"""
    name: str
    """Backup name"""
    store_id: str
    """Backup store id"""
    updated_at: str
    """Backup updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StoreBackupInfo":
        return cls(
            auto_backup=d.get("autoBackup"),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            name=d.get("name"),
            store_id=d.get("storeId"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_backup is not None:
            out["autoBackup"] = self.auto_backup
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
