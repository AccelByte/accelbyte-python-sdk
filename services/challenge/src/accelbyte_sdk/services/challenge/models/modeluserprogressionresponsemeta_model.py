# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserprogressionperiodresponsemeta_model import (
    ModelUserProgressionPeriodResponseMeta,
)


@dataclass(kw_only=True)
class ModelUserProgressionResponseMeta:
    """Challenge and user metadata included in a progression response."""

    code: str
    """Challenge code"""
    description: str
    """Optional text description of the challenge."""
    end_date: str | None = None
    """Timestamp when the challenge ends. Format: ISO 8601 (RFC 3339)."""
    name: str
    """Display name of the challenge."""
    period: ModelUserProgressionPeriodResponseMeta
    start_date: str
    """Timestamp when the challenge starts. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserProgressionResponseMeta":
        return cls(
            code=d.get("code"),
            description=d.get("description"),
            end_date=d.get("endDate"),
            name=d.get("name"),
            period=ModelUserProgressionPeriodResponseMeta.from_dict(d["period"])
            if d.get("period")
            else None,
            start_date=d.get("startDate"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.description is not None:
            out["description"] = self.description
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.name is not None:
            out["name"] = self.name
        if self.period is not None:
            out["period"] = self.period.to_dict()
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
