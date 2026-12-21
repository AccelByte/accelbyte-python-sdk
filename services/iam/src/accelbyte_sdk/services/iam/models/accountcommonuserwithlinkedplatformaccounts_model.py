# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonplatformaccount_model import AccountcommonPlatformAccount


@dataclass(kw_only=True)
class AccountcommonUserWithLinkedPlatformAccounts:
    """User with their linked platform account details."""

    display_name: str
    """Display name of the user."""
    email_address: str
    """Email address of the user."""
    linked_platforms: list[AccountcommonPlatformAccount]
    """List of linked platform accounts."""
    namespace: str
    """Namespace the user belongs to."""
    unique_display_name: str
    """Unique display name distinct across the namespace."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "AccountcommonUserWithLinkedPlatformAccounts":
        return cls(
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            linked_platforms=[
                AccountcommonPlatformAccount.from_dict(x)
                for x in d.get("linkedPlatforms") or []
            ],
            namespace=d.get("namespace"),
            unique_display_name=d.get("uniqueDisplayName"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.linked_platforms is not None:
            out["linkedPlatforms"] = [x.to_dict() for x in self.linked_platforms]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
