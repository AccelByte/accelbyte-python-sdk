# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelVerificationCodeResponse:
    """Verification codes for specific account actions, such as registration, upgrade, password reset, and email change."""

    account_registration: str
    """Verification code for account registration."""
    account_upgrade: str
    """Verification code for account upgrade."""
    password_reset: str
    """Verification code for password reset."""
    update_email: str
    """Timestamp of the last email update verification. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelVerificationCodeResponse":
        return cls(
            account_registration=d.get("accountRegistration"),
            account_upgrade=d.get("accountUpgrade"),
            password_reset=d.get("passwordReset"),
            update_email=d.get("updateEmail"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.account_registration is not None:
            out["accountRegistration"] = self.account_registration
        if self.account_upgrade is not None:
            out["accountUpgrade"] = self.account_upgrade
        if self.password_reset is not None:
            out["passwordReset"] = self.password_reset
        if self.update_email is not None:
            out["updateEmail"] = self.update_email
        return out
