# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonuserwithlinkedplatformaccounts_model import (
    AccountcommonUserWithLinkedPlatformAccounts,
)


@dataclass(kw_only=True)
class AccountcommonConflictedUserPlatformAccounts:
    """Platform account entries that conflict with an existing user identity."""

    platform_user_id: str
    """User identifier on the third-party platform."""
    publisher_accounts: list[AccountcommonUserWithLinkedPlatformAccounts]
    """Publisher accounts linked to this platform identity."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "AccountcommonConflictedUserPlatformAccounts":
        return cls(
            platform_user_id=d.get("platformUserID"),
            publisher_accounts=[
                AccountcommonUserWithLinkedPlatformAccounts.from_dict(x)
                for x in d.get("publisherAccounts") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_user_id is not None:
            out["platformUserID"] = self.platform_user_id
        if self.publisher_accounts is not None:
            out["publisherAccounts"] = [x.to_dict() for x in self.publisher_accounts]
        return out
