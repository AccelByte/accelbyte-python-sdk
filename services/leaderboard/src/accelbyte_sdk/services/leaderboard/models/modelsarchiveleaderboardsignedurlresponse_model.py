# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsArchiveLeaderboardSignedURLResponse:
    """Response containing a signed URL for downloading archived leaderboard ranking data."""

    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard."""
    url: str
    """Pre-signed URL for downloading the archived ranking data."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsArchiveLeaderboardSignedURLResponse":
        return cls(
            leaderboard_code=d.get("leaderboardCode"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        if self.url is not None:
            out["url"] = self.url
        return out
