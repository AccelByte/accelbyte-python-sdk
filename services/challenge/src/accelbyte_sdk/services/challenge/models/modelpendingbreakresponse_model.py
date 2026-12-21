# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrecoverablecycleresponse_model import ModelRecoverableCycleResponse


@dataclass(kw_only=True)
class ModelPendingBreakResponse:
    hold_until: str
    """When the hold ends. Format: ISO 8601 (RFC 3339), in UTC."""
    recoverable_cycles: list[ModelRecoverableCycleResponse]
    """Missed cycles still to recover, oldest first."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPendingBreakResponse":
        return cls(
            hold_until=d.get("holdUntil"),
            recoverable_cycles=[
                ModelRecoverableCycleResponse.from_dict(x)
                for x in d.get("recoverableCycles") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.hold_until is not None:
            out["holdUntil"] = self.hold_until
        if self.recoverable_cycles is not None:
            out["recoverableCycles"] = [x.to_dict() for x in self.recoverable_cycles]
        return out
