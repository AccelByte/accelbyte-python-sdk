# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapiadminreasonresponse_model import RestapiAdminReasonResponse


@dataclass(kw_only=True)
class RestapiReasonGroupResponse:
    """Reason group with its associated reasons."""

    id_: str
    """Unique identifier for the reason group."""
    reasons: list[RestapiAdminReasonResponse] | None = None
    """Reasons belonging to this group."""
    title: str
    """Title of the reason group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiReasonGroupResponse":
        return cls(
            id_=d.get("id"),
            reasons=[
                RestapiAdminReasonResponse.from_dict(x) for x in d.get("reasons") or []
            ],
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.reasons is not None:
            out["reasons"] = [x.to_dict() for x in self.reasons]
        if self.title is not None:
            out["title"] = self.title
        return out
