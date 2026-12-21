# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LegalReadinessStatusResponse:
    """Indicates whether the legal service data is ready to serve requests."""

    is_ready: bool | None = None
    """Whether the legal service data is fully loaded and ready."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LegalReadinessStatusResponse":
        return cls(
            is_ready=d.get("isReady"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_ready is not None:
            out["isReady"] = self.is_ready
        return out
