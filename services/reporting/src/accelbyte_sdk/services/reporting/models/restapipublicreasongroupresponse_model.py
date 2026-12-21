# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiPublicReasonGroupResponse:
    """Reason group with its ID and title."""

    id_: str
    """Unique identifier for the reason group."""
    title: str
    """Title of the reason group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiPublicReasonGroupResponse":
        return cls(
            id_=d.get("id"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.title is not None:
            out["title"] = self.title
        return out
