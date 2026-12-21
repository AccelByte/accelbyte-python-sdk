# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiUpdateReasonGroupRequest:
    """Request to update a reason group's title or associated reasons."""

    reason_ids: list[str] | None = None
    """List of reason IDs to associate with the group."""
    title: str
    """Max 256 chars"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiUpdateReasonGroupRequest":
        return cls(
            reason_ids=d.get("reasonIds", []),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reason_ids is not None:
            out["reasonIds"] = self.reason_ids
        if self.title is not None:
            out["title"] = self.title
        return out
