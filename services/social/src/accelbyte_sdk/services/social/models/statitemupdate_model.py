# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatItemUpdate:
    """Request body for updating a stat item value using a specified strategy."""

    additional_data: dict[str, Any] | None = None
    """Metadata to include with the update event."""
    update_strategy: str
    """The update strategy to apply. Valid values: `INCREMENT`, `MAX`, `MIN`, `OVERRIDE`."""
    value: float
    """The new value to apply according to the chosen update strategy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatItemUpdate":
        return cls(
            additional_data=d.get("additionalData"),
            update_strategy=d.get("updateStrategy"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.update_strategy is not None:
            out["updateStrategy"] = self.update_strategy
        if self.value is not None:
            out["value"] = self.value
        return out
