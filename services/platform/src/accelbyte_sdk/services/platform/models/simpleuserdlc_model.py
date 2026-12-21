# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SimpleUserDLC:
    """Simplified DLC ownership record for a user."""

    dlc_id: str | None = None
    """Unique identifier of the DLC."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleUserDLC":
        return cls(
            dlc_id=d.get("dlcId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.dlc_id is not None:
            out["dlcId"] = self.dlc_id
        return out
