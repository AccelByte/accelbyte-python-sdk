# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelAdminBulkUserRequest:
    """Batch user lookup request for admin operations."""

    find_by_publisher_namespace: bool | None = None
    """Whether to search by publisher namespace instead of game namespace."""
    user_ids: list[str]
    """List of user IDs to look up."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAdminBulkUserRequest":
        return cls(
            find_by_publisher_namespace=d.get("findByPublisherNamespace"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.find_by_publisher_namespace is not None:
            out["findByPublisherNamespace"] = self.find_by_publisher_namespace
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
