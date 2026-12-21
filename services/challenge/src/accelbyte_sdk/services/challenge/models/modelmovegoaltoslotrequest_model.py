# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelMoveGoalToSlotRequest:
    slot_index: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelMoveGoalToSlotRequest":
        return cls(
            slot_index=d.get("slotIndex"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.slot_index is not None:
            out["slotIndex"] = self.slot_index
        return out
