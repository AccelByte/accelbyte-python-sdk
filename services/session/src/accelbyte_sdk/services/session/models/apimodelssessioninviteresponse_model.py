# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsSessionInviteResponse:
    """Response after sending a session invitation."""

    platform_user_id: str
    """Platform-specific user ID of the invited player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsSessionInviteResponse":
        return cls(
            platform_user_id=d.get("platformUserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_user_id is not None:
            out["platformUserID"] = self.platform_user_id
        return out
