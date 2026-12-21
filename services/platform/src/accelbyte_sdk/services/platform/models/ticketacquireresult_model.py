# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TicketAcquireResult:
    """Result of a ticket acquisition request."""

    values: list[str] | None = None
    """Acquired values"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TicketAcquireResult":
        return cls(
            values=d.get("values", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.values is not None:
            out["values"] = self.values
        return out
