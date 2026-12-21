# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformdlcentry_model import PlatformDLCEntry


@dataclass(kw_only=True)
class PlatformDLCConfigInfo:
    """DLC configuration for a platform, mapping platform DLC IDs to AccelByte items."""

    data: list[PlatformDLCEntry] | None = None
    """List of DLC mapping entries for this platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformDLCConfigInfo":
        return cls(
            data=[PlatformDLCEntry.from_dict(x) for x in d.get("data") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
