# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelcurrentroundslotresponse_model import ModelCurrentRoundSlotResponse
from .modeltemplateslotresponse_model import ModelTemplateSlotResponse


@dataclass(kw_only=True)
class ModelGetSlotsResponse:
    current_round: list[ModelCurrentRoundSlotResponse]
    template_slots: list[ModelTemplateSlotResponse] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetSlotsResponse":
        return cls(
            current_round=[
                ModelCurrentRoundSlotResponse.from_dict(x)
                for x in d.get("currentRound") or []
            ],
            template_slots=[
                ModelTemplateSlotResponse.from_dict(x)
                for x in d.get("templateSlots") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_round is not None:
            out["currentRound"] = [x.to_dict() for x in self.current_round]
        if self.template_slots is not None:
            out["templateSlots"] = [x.to_dict() for x in self.template_slots]
        return out
