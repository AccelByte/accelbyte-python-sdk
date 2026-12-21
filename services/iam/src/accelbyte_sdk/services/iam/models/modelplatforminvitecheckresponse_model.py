# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformInviteCheckResponse:
    email_address: str | None = None
    """Email address of the platform account. Not returned when the status is taken."""
    platform_display_name: str | None = None
    """Display name of the platform account. Not returned when the status is taken or the platform has no display name."""
    status: str
    """Result of the account check. Possible values: new (no account uses this email), link (an admin account uses this email and can be linked), taken (a non-admin account uses this email)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformInviteCheckResponse":
        return cls(
            email_address=d.get("emailAddress"),
            platform_display_name=d.get("platformDisplayName"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.status is not None:
            out["status"] = self.status
        return out
