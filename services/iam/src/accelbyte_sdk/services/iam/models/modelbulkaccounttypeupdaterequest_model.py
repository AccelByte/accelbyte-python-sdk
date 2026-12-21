# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelBulkAccountTypeUpdateRequest:
    """Request to update the account type for the specified users."""

    test_account: bool
    """Whether to mark the accounts as test accounts."""
    user_ids: list[str]
    """Max userId is 100"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBulkAccountTypeUpdateRequest":
        return cls(
            test_account=d.get("testAccount"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.test_account is not None:
            out["testAccount"] = self.test_account
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
