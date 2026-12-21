# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsPlayersCurrentPlatformRequest:
    """Request to retrieve the current platform for a list of players."""

    user_i_ds: list[str]
    """List of AccelByte user IDs to query platform information for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPlayersCurrentPlatformRequest":
        return cls(
            user_i_ds=d.get("userIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_i_ds is not None:
            out["userIDs"] = self.user_i_ds
        return out
