# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementUpdate:
    """A DTO object for updating entitlement API call. Leave the field empty if don't want to update."""

    collection_id: str | None = None
    """Entitlement collection id, length 1-128"""
    end_date: str | None = None
    """End date of the entitlement. yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    null_field_list: list[str] | None = None
    """List of field names to set to null in this update."""
    origin: str | None = None
    """Origin of the entitlement"""
    reason: str | None = None
    """Update reason"""
    start_date: str | None = None
    """Start date of the entitlement. yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    status: str | None = None
    """Updated status for the entitlement. Valid values: ACTIVE, CONSUMED, INACTIVE, REVOKED, SOLD."""
    use_count: int | None = None
    """UseCount of a consumable entitlement"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementUpdate":
        return cls(
            collection_id=d.get("collectionId"),
            end_date=d.get("endDate"),
            null_field_list=d.get("nullFieldList", []),
            origin=d.get("origin"),
            reason=d.get("reason"),
            start_date=d.get("startDate"),
            status=d.get("status"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.collection_id is not None:
            out["collectionId"] = self.collection_id
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.null_field_list is not None:
            out["nullFieldList"] = self.null_field_list
        if self.origin is not None:
            out["origin"] = self.origin
        if self.reason is not None:
            out["reason"] = self.reason
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.status is not None:
            out["status"] = self.status
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
