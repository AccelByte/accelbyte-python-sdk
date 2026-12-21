# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TierReorder:
    """Request body for reordering a tier within the season."""

    new_index: int | None = None
    """Target position for the tier after reordering. Zero-based. Use -1 to move the tier to the end."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TierReorder":
        return cls(
            new_index=d.get("newIndex"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.new_index is not None:
            out["newIndex"] = self.new_index
        return out
