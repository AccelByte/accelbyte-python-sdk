# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SeasonCloneRequest:
    """A DTO object for clone season API call."""

    end: str
    """End date time"""
    name: str
    """Name, max length is 127"""
    start: str
    """Start date time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SeasonCloneRequest":
        return cls(
            end=d.get("end"),
            name=d.get("name"),
            start=d.get("start"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end is not None:
            out["end"] = self.end
        if self.name is not None:
            out["name"] = self.name
        if self.start is not None:
            out["start"] = self.start
        return out
