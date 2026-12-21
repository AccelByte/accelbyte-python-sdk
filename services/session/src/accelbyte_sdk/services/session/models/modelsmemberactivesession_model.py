# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMemberActiveSession:
    """Active session tracking record for a member."""

    created_at: str
    """Timestamp of record creation. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier of this active session record."""
    member_id: str
    """AccelByte user ID of the member."""
    namespace: str
    """Game namespace this record belongs to."""
    session_i_ds: list[str]
    """List of session IDs the member is currently active in."""
    session_template: str
    """Name of the session configuration template used."""
    total: int
    """Total number of active sessions for this member."""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMemberActiveSession":
        return cls(
            created_at=d.get("CreatedAt"),
            id_=d.get("ID"),
            member_id=d.get("MemberID"),
            namespace=d.get("Namespace"),
            session_i_ds=d.get("SessionIDs", []),
            session_template=d.get("SessionTemplate"),
            total=d.get("Total"),
            updated_at=d.get("UpdatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.member_id is not None:
            out["MemberID"] = self.member_id
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.session_i_ds is not None:
            out["SessionIDs"] = self.session_i_ds
        if self.session_template is not None:
            out["SessionTemplate"] = self.session_template
        if self.total is not None:
            out["Total"] = self.total
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        return out
