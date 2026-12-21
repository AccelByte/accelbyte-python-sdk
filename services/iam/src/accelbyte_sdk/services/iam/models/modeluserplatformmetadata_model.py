# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserPlatformMetadata:
    """Platform-specific metadata associated with a user account."""

    metadata: dict[str, Any]
    """Key-value metadata for the platform account."""
    namespace: str
    """The namespace of this metadata query from"""
    platform_user_id: str
    """User identifier on the third-party platform."""
    user_id: str
    """Publisher user ID for the account. Deprecated; will be retired in a future release."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPlatformMetadata":
        return cls(
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            platform_user_id=d.get("platformUserId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
