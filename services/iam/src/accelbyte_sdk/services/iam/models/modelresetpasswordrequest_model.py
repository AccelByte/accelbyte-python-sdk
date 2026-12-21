# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelResetPasswordRequest:
    """Request to set a new password using a verification code."""

    client_id: str | None = None
    """For tracking which client this request comes from"""
    code: str
    """Verification code sent to the user for password reset."""
    email_address: str
    """Email address of the account to reset."""
    language_tag: str | None = None
    """BCP 47 language tag for the response locale."""
    new_password: str
    """New password to set for the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelResetPasswordRequest":
        return cls(
            client_id=d.get("clientId"),
            code=d.get("code"),
            email_address=d.get("emailAddress"),
            language_tag=d.get("languageTag"),
            new_password=d.get("newPassword"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.code is not None:
            out["code"] = self.code
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.new_password is not None:
            out["newPassword"] = self.new_password
        return out
