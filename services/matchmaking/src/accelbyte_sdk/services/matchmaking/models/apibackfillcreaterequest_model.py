# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIBackFillCreateRequest:
    """Request body for creating a backfill ticket."""

    match_pool: str
    """Name of the match pool to create the backfill ticket for."""
    session_id: str
    """Unique identifier of the game session requesting backfill."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackFillCreateRequest":
        return cls(
            match_pool=d.get("matchPool"),
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out
