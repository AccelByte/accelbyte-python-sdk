# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapipublicreasongroupresponse_model import RestapiPublicReasonGroupResponse


@dataclass(kw_only=True)
class RestapiAdminReasonResponse:
    """Reason record with title, description, and associated groups."""

    created_at: str
    """Creation timestamp for the reason. Format: ISO 8601 (RFC 3339)."""
    description: str
    """Free-text description of the reason."""
    groups: list[RestapiPublicReasonGroupResponse] | None = None
    """Reason groups this reason belongs to."""
    id_: str
    """Unique identifier for the reason."""
    namespace: str
    """Namespace the reason belongs to."""
    title: str
    """Title of the reason."""
    updated_at: str
    """Timestamp when the reason was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiAdminReasonResponse":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            groups=[
                RestapiPublicReasonGroupResponse.from_dict(x)
                for x in d.get("groups") or []
            ],
            id_=d.get("id"),
            namespace=d.get("namespace"),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.groups is not None:
            out["groups"] = [x.to_dict() for x in self.groups]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
