# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RetrieveTimeResponse:
    """Server time response."""

    current_time: str | None = None
    """Current server time. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RetrieveTimeResponse":
        return cls(
            current_time=d.get("currentTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_time is not None:
            out["currentTime"] = self.current_time
        return out
