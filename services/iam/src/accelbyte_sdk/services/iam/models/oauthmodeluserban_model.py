# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelUserBan:
    """Active ban record embedded in a token response."""

    comment: str
    """Administrative comment explaining the reason for the ban."""
    end_date: int
    """Unix timestamp when the ban expires."""
    reason: str
    """Reason code for the ban."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelUserBan":
        return cls(
            comment=d.get("comment"),
            end_date=d.get("endDate"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.comment is not None:
            out["comment"] = self.comment
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.reason is not None:
            out["reason"] = self.reason
        return out
