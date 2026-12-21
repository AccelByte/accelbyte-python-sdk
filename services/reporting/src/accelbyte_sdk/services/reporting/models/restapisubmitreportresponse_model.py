# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiSubmitReportResponse:
    """Report submission result, including the associated ticket details."""

    category: str
    """Report category. Valid values: CHAT, EXTENSION, UGC, USER."""
    created_at: str
    """Creation timestamp for the report. Format: ISO 8601 (RFC 3339)."""
    extension_category: str | None = None
    """Extension sub-category, if the report category is EXTENSION."""
    namespace: str
    """Namespace the report belongs to."""
    object_id: str
    """Unique identifier for the reported content object."""
    object_type: str
    """The reported object's content type."""
    status: str
    """Current status of the ticket. Valid values: AUTO_MODERATED, CLOSED, OPEN, UNKNOWN."""
    ticket_id: str
    """Unique identifier for the ticket associated with this report."""
    updated_at: str
    """Timestamp when the report was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the reported user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiSubmitReportResponse":
        return cls(
            category=d.get("category"),
            created_at=d.get("createdAt"),
            extension_category=d.get("extensionCategory"),
            namespace=d.get("namespace"),
            object_id=d.get("objectId"),
            object_type=d.get("objectType"),
            status=d.get("status"),
            ticket_id=d.get("ticketId"),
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.object_id is not None:
            out["objectId"] = self.object_id
        if self.object_type is not None:
            out["objectType"] = self.object_type
        if self.status is not None:
            out["status"] = self.status
        if self.ticket_id is not None:
            out["ticketId"] = self.ticket_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
