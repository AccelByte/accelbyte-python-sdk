# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserPasswordUpdateV3Request:
    """Request to change the user account password, with optional MFA verification."""

    language_tag: str
    """BCP 47 language tag for the notification email locale."""
    mfa_token: str | None = None
    """MFA token to verify the identity change. Required when MFA is active."""
    new_password: str
    """New password to set."""
    old_password: str
    """Current password to confirm the identity."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPasswordUpdateV3Request":
        return cls(
            language_tag=d.get("languageTag"),
            mfa_token=d.get("mfaToken"),
            new_password=d.get("newPassword"),
            old_password=d.get("oldPassword"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.mfa_token is not None:
            out["mfaToken"] = self.mfa_token
        if self.new_password is not None:
            out["newPassword"] = self.new_password
        if self.old_password is not None:
            out["oldPassword"] = self.old_password
        return out
