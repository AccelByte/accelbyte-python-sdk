# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetClaimByKeysReq:
    """Request body for claiming a fleet by claim keys."""

    claim_keys: list[str]
    """Claim keys used to identify an available fleet."""
    regions: list[str]
    """Regions to search when claiming a fleet."""
    session_id: str
    """Unique identifier for the session requesting the fleet claim."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetClaimByKeysReq":
        return cls(
            claim_keys=d.get("claimKeys", []),
            regions=d.get("regions", []),
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.claim_keys is not None:
            out["claimKeys"] = self.claim_keys
        if self.regions is not None:
            out["regions"] = self.regions
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out
