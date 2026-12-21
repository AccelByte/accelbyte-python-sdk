# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOUserPlatformAccountClosureHistory:
    """Record of a user's platform account closure event."""

    closed_date: int
    """Timestamp when the platform closed the account, in Unix epoch milliseconds."""
    environment: str
    """AccelByte environment where the closure occurred."""
    namespace: str
    """Namespace the account closure belongs to."""
    platform: str
    """Platform identifier of the closed account, such as steamnetwork, xbox, or psn."""
    platform_user_id: str
    """User identifier on the third-party platform for the closed account."""
    user_id: str
    """AccelByte user ID of the closed account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOUserPlatformAccountClosureHistory":
        return cls(
            closed_date=d.get("closedDate"),
            environment=d.get("environment"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            platform_user_id=d.get("platformUserId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.closed_date is not None:
            out["closedDate"] = self.closed_date
        if self.environment is not None:
            out["environment"] = self.environment
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
