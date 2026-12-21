# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelInvitationHistoryResponse:
    """Invitation history entry for a user."""

    accepted: bool
    """Whether the invitation has been accepted."""
    created_at: str
    """Invitation creation timestamp, in ISO 8601 (RFC 3339) format."""
    inviter: str
    """User ID of the person who sent the invitation."""
    namespace: str
    """Namespace of the invitation."""
    updated_at: str
    """Timestamp when the invitation was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInvitationHistoryResponse":
        return cls(
            accepted=d.get("accepted"),
            created_at=d.get("createdAt"),
            inviter=d.get("inviter"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted is not None:
            out["accepted"] = self.accepted
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.inviter is not None:
            out["inviter"] = self.inviter
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
