# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatResetInfo:
    """Request body for resetting a stat item, with optional metadata to include in the reset event."""

    additional_data: dict[str, Any] | None = None
    """Metadata to include with the reset event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatResetInfo":
        return cls(
            additional_data=d.get("additionalData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        return out
