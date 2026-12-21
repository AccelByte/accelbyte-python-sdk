# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class KeyInfo:
    """Individual redemption key record with acquisition status and group membership."""

    acquire_order_no: str | None = None
    """Order No. that grant this key"""
    acquire_user_id: str | None = None
    """User Id who get this key"""
    created_at: str
    """Timestamp when this key was created. Format: ISO 8601."""
    id_: str
    """Key id"""
    key_file: str
    """Key upload file"""
    key_group_id: str
    """Unique identifier for the key group this key belongs to."""
    namespace: str
    """Game namespace."""
    status: str
    """Current status of this key. Valid values: ACQUIRED, ACTIVE."""
    updated_at: str
    """Timestamp when this key was last updated. Format: ISO 8601."""
    value: str
    """Key value"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "KeyInfo":
        return cls(
            acquire_order_no=d.get("acquireOrderNo"),
            acquire_user_id=d.get("acquireUserId"),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            key_file=d.get("keyFile"),
            key_group_id=d.get("keyGroupId"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acquire_order_no is not None:
            out["acquireOrderNo"] = self.acquire_order_no
        if self.acquire_user_id is not None:
            out["acquireUserId"] = self.acquire_user_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.key_file is not None:
            out["keyFile"] = self.key_file
        if self.key_group_id is not None:
            out["keyGroupId"] = self.key_group_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
