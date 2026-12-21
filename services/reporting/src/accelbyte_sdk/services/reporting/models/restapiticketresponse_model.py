# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiTicketResponse:
    """Moderation ticket grouping reports for a specific content object or user."""

    category: str
    """Report category. Valid values: CHAT, EXTENSION, UGC, USER."""
    created_at: str
    """Creation timestamp for the ticket. Format: ISO 8601 (RFC 3339)."""
    extension_category: str | None = None
    """Extension sub-category, if the ticket category is EXTENSION."""
    id_: str
    """Unique identifier for the ticket."""
    namespace: str
    """Namespace the ticket belongs to."""
    notes: str
    """Moderation notes added on ticket resolution."""
    object_id: str
    """Unique identifier for the reported content object."""
    object_type: str
    """The reported object's content type."""
    reports_count: int
    """Number of reports associated with this ticket."""
    status: str
    """Current status of the ticket. Valid values: AUTO_MODERATED, CLOSED, OPEN, UNKNOWN."""
    updated_at: str
    """Timestamp when the ticket was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the reported user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiTicketResponse":
        return cls(
            category=d.get("category"),
            created_at=d.get("createdAt"),
            extension_category=d.get("extensionCategory"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            notes=d.get("notes"),
            object_id=d.get("objectId"),
            object_type=d.get("objectType"),
            reports_count=d.get("reportsCount"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category is not None:
            out["category"] = self.category
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.notes is not None:
            out["notes"] = self.notes
        if self.object_id is not None:
            out["objectId"] = self.object_id
        if self.object_type is not None:
            out["objectType"] = self.object_type
        if self.reports_count is not None:
            out["reportsCount"] = self.reports_count
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
