# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelEmailUpdateRequest:
    """Request to update the email address on a user account."""

    code: str
    """Email verification code sent to confirm the change."""
    email_address: str
    """New email address to set on the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelEmailUpdateRequest":
        return cls(
            code=d.get("code"),
            email_address=d.get("emailAddress"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        return out
