# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalinschedulesresponse_model import ModelGoalInSchedulesResponse


@dataclass(kw_only=True)
class ModelTemplateSlotResponse:
    goals: list[ModelGoalInSchedulesResponse]
    index: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTemplateSlotResponse":
        return cls(
            goals=[
                ModelGoalInSchedulesResponse.from_dict(x) for x in d.get("goals") or []
            ],
            index=d.get("index"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.goals is not None:
            out["goals"] = [x.to_dict() for x in self.goals]
        if self.index is not None:
            out["index"] = self.index
        return out
