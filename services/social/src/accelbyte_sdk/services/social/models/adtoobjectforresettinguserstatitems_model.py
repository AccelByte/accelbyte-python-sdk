# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ADTOObjectForResettingUserStatItems:
    """Request body for resetting a stat item to its configured default value."""

    additional_data: dict[str, Any] | None = None
    """Metadata to include with the stat item reset event."""
    stat_code: str
    """The stat code identifying the stat item to reset."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ADTOObjectForResettingUserStatItems":
        return cls(
            additional_data=d.get("additionalData"),
            stat_code=d.get("statCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        return out
