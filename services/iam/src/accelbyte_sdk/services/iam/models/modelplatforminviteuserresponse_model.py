# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformInviteUserResponse:
    email_address: str
    """Email address of the invited user, taken from the platform account."""
    invitation_id: str
    """ID of the created invitation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformInviteUserResponse":
        return cls(
            email_address=d.get("emailAddress"),
            invitation_id=d.get("invitationId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.invitation_id is not None:
            out["invitationId"] = self.invitation_id
        return out
