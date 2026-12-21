# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiReportResponse:
    """Individual report submitted by a user against a content object or another user."""

    additional_info: dict[str, Any]
    """Structured information about the reported content, in JSON format."""
    category: str
    """Report category. Valid values: CHAT, EXTENSION, UGC, USER."""
    comment: str
    """Optional comment provided by the reporter."""
    created_at: str
    """Creation timestamp for the report. Format: ISO 8601 (RFC 3339)."""
    extension_category: str | None = None
    """Extension sub-category, if the report category is EXTENSION."""
    id_: str
    """Unique identifier for the report."""
    namespace: str
    """Namespace the report belongs to."""
    object_id: str
    """Unique identifier for the reported content object."""
    object_type: str
    """The reported object's content type."""
    reason: str
    """Reason provided for the report."""
    reporter_id: str
    """Unique identifier for the user who submitted the report."""
    ticket_id: str
    """Unique identifier for the ticket associated with this report."""
    updated_at: str
    """Timestamp when the report was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the reported user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiReportResponse":
        return cls(
            additional_info=d.get("additionalInfo"),
            category=d.get("category"),
            comment=d.get("comment"),
            created_at=d.get("createdAt"),
            extension_category=d.get("extensionCategory"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            object_id=d.get("objectId"),
            object_type=d.get("objectType"),
            reason=d.get("reason"),
            reporter_id=d.get("reporterId"),
            ticket_id=d.get("ticketId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_info is not None:
            out["additionalInfo"] = self.additional_info
        if self.category is not None:
            out["category"] = self.category
        if self.comment is not None:
            out["comment"] = self.comment
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.object_id is not None:
            out["objectId"] = self.object_id
        if self.object_type is not None:
            out["objectType"] = self.object_type
        if self.reason is not None:
            out["reason"] = self.reason
        if self.reporter_id is not None:
            out["reporterId"] = self.reporter_id
        if self.ticket_id is not None:
            out["ticketId"] = self.ticket_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
