# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsXRayConfigHTTPResponse:
    """X-Ray analytics configuration response, including the list of whitelisted users."""

    whitelisted_users: list[str]
    """User IDs whitelisted to receive X-Ray analytics data."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsXRayConfigHTTPResponse":
        return cls(
            whitelisted_users=d.get("whitelistedUsers", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.whitelisted_users is not None:
            out["whitelistedUsers"] = self.whitelisted_users
        return out
