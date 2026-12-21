# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelfailedclaimreward_model import ModelFailedClaimReward
from .modeluserreward_model import ModelUserReward


@dataclass(kw_only=True)
class APIPartialClaimErrorBody:
    attributes: dict[str, str]
    """Key-value attributes providing context about the error."""
    error_code: int
    """Numeric error code identifying the error."""
    error_message: str
    """Human-readable message describing the error."""
    failed: list[ModelFailedClaimReward]
    """Rewards not granted, each with a stable reason code."""
    granted: list[ModelUserReward]
    """Rewards granted by this call."""
    message: str
    """Detailed error message providing further context."""
    name: str
    """Short name or code for the error type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPartialClaimErrorBody":
        return cls(
            attributes=d.get("attributes"),
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            failed=[ModelFailedClaimReward.from_dict(x) for x in d.get("failed") or []],
            granted=[ModelUserReward.from_dict(x) for x in d.get("granted") or []],
            message=d.get("message"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.failed is not None:
            out["failed"] = [x.to_dict() for x in self.failed]
        if self.granted is not None:
            out["granted"] = [x.to_dict() for x in self.granted]
        if self.message is not None:
            out["message"] = self.message
        if self.name is not None:
            out["name"] = self.name
        return out
