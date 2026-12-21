# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonplatformaccount_model import AccountcommonPlatformAccount


@dataclass(kw_only=True)
class AccountcommonUserWithPlatformAccounts:
    """User with their linked platform account details."""

    linked_platforms: list[AccountcommonPlatformAccount]
    """List of linked platform accounts."""
    namespace: str
    """Namespace the user belongs to."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonUserWithPlatformAccounts":
        return cls(
            linked_platforms=[
                AccountcommonPlatformAccount.from_dict(x)
                for x in d.get("linkedPlatforms") or []
            ],
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.linked_platforms is not None:
            out["linkedPlatforms"] = [x.to_dict() for x in self.linked_platforms]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
