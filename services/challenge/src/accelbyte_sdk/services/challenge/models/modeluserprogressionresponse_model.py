# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelcyclestateresponse_model import ModelCycleStateResponse
from .modelgoalprogressionresponse_model import ModelGoalProgressionResponse
from .modeluserprogressionresponsemeta_model import ModelUserProgressionResponseMeta
from .modelpagination_model import ModelPagination
from .modelrecoverystatusresponse_model import ModelRecoveryStatusResponse
from .modeltrackresponse_model import ModelTrackResponse


@dataclass(kw_only=True)
class ModelUserProgressionResponse:
    """Paginated list of a user's goal progressions for a challenge."""

    cycles: list[ModelCycleStateResponse] | None = None
    """State of every cycle of the player's current loop (at most 366 entries)."""
    data: list[ModelGoalProgressionResponse]
    """Goal progressions on the current page."""
    meta: ModelUserProgressionResponseMeta
    paging: ModelPagination
    recovery: ModelRecoveryStatusResponse | None = None
    """What the player can recover now."""
    track: ModelTrackResponse | None = None
    """The player's place on the track of a cumulative or streak challenge."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserProgressionResponse":
        return cls(
            cycles=[
                ModelCycleStateResponse.from_dict(x) for x in d.get("cycles") or []
            ],
            data=[
                ModelGoalProgressionResponse.from_dict(x) for x in d.get("data") or []
            ],
            meta=ModelUserProgressionResponseMeta.from_dict(d["meta"])
            if d.get("meta")
            else None,
            paging=ModelPagination.from_dict(d["paging"]) if d.get("paging") else None,
            recovery=ModelRecoveryStatusResponse.from_dict(d["recovery"])
            if d.get("recovery")
            else None,
            track=ModelTrackResponse.from_dict(d["track"]) if d.get("track") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cycles is not None:
            out["cycles"] = [x.to_dict() for x in self.cycles]
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.meta is not None:
            out["meta"] = self.meta.to_dict()
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.recovery is not None:
            out["recovery"] = self.recovery.to_dict()
        if self.track is not None:
            out["track"] = self.track.to_dict()
        return out
