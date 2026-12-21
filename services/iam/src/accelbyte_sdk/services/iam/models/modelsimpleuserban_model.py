# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelSimpleUserBan:
    """Summary of a ban applied to a user."""

    ban: str
    """Ban type identifier."""
    end_date: int
    """Unix timestamp when the ban expires."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSimpleUserBan":
        return cls(
            ban=d.get("ban"),
            end_date=d.get("endDate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban
        if self.end_date is not None:
            out["endDate"] = self.end_date
        return out
