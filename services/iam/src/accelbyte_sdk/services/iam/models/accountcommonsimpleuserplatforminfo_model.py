# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonSimpleUserPlatformInfo:
    """Platform user details for a linked third-party account."""

    display_name: str | None = None
    """Display name on the linked platform."""
    linked_at: str
    """Platform linking timestamp, in ISO 8601 (RFC 3339) format."""
    namespace: str
    """Namespace the linked account belongs to."""
    origin_namespace: str
    """Original namespace of the account."""
    platform_id: str | None = None
    """Third-party platform identifier."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonSimpleUserPlatformInfo":
        return cls(
            display_name=d.get("displayName"),
            linked_at=d.get("linkedAt"),
            namespace=d.get("namespace"),
            origin_namespace=d.get("originNamespace"),
            platform_id=d.get("platformId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.linked_at is not None:
            out["linkedAt"] = self.linked_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.origin_namespace is not None:
            out["originNamespace"] = self.origin_namespace
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        return out
