# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetClaimReq:
    """Request body for claiming a fleet in a specific region."""

    region: str
    """Region where the client should claim the fleet."""
    session_id: str
    """Unique identifier for the session requesting the fleet claim."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetClaimReq":
        return cls(
            region=d.get("region"),
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.region is not None:
            out["region"] = self.region
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out
