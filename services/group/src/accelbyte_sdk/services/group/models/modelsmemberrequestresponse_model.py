# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMemberRequestResponse:
    """Details of a group membership request, including the user, group, and request type."""

    group_id: str
    """Unique identifier for the group."""
    request_type: str
    """Type of membership request, indicating whether the user joined or received an invitation."""
    user_id: str
    """Unique identifier for the requesting or invited user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMemberRequestResponse":
        return cls(
            group_id=d.get("groupId"),
            request_type=d.get("requestType"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.request_type is not None:
            out["requestType"] = self.request_type
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
