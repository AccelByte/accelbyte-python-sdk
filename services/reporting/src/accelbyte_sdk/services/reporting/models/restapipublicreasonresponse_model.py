# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiPublicReasonResponse:
    """Publicly visible reason with its title and description."""

    description: str
    """Free-text description of the reason."""
    title: str
    """Title of the reason."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiPublicReasonResponse":
        return cls(
            description=d.get("description"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.title is not None:
            out["title"] = self.title
        return out
