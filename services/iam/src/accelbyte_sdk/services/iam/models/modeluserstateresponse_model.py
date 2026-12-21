# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserStateResponse:
    """Account state flags for a user, including verification and deletion status."""

    email_verified: bool
    """Whether the user has verified their email address."""
    enabled: bool
    """Whether the account is active and able to log in."""
    full_account: bool
    """Whether the account has a verified email address, making it a full account."""
    test_account: bool
    """Whether the account is marked as a test account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserStateResponse":
        return cls(
            email_verified=d.get("emailVerified"),
            enabled=d.get("enabled"),
            full_account=d.get("fullAccount"),
            test_account=d.get("testAccount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_verified is not None:
            out["emailVerified"] = self.email_verified
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.full_account is not None:
            out["fullAccount"] = self.full_account
        if self.test_account is not None:
            out["testAccount"] = self.test_account
        return out
