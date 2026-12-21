# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserInvitationHistory:
    """Record of a namespace invitation sent to a user."""

    accepted: bool
    """Whether the invitation has been accepted."""
    invitee: str
    """Email address or identifier of the invited user."""
    updated_at: str
    """Timestamp when the invitation status was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserInvitationHistory":
        return cls(
            accepted=d.get("accepted"),
            invitee=d.get("invitee"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted is not None:
            out["accepted"] = self.accepted
        if self.invitee is not None:
            out["invitee"] = self.invitee
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
