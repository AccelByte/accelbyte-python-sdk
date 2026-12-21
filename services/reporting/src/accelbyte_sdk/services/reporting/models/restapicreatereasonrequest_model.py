# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiCreateReasonRequest:
    """Request to create a new report reason."""

    description: str
    """Max 280 chars"""
    group_ids: list[str]
    """List of reason group IDs to associate the reason with."""
    title: str
    """Max 256 chars"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiCreateReasonRequest":
        return cls(
            description=d.get("description"),
            group_ids=d.get("groupIds", []),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.group_ids is not None:
            out["groupIds"] = self.group_ids
        if self.title is not None:
            out["title"] = self.title
        return out
