# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapipublicreasonresponse_model import RestapiPublicReasonResponse


@dataclass(kw_only=True)
class RestapiUnusedReasonListResponse:
    """List of reasons not currently assigned to any reason group."""

    reasons: list[RestapiPublicReasonResponse]
    """List of unused reasons."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiUnusedReasonListResponse":
        return cls(
            reasons=[
                RestapiPublicReasonResponse.from_dict(x) for x in d.get("reasons") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reasons is not None:
            out["reasons"] = [x.to_dict() for x in self.reasons]
        return out
