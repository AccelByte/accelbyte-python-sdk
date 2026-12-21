# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelpendingbreakresponse_model import ModelPendingBreakResponse
from .modelpreviousrunresponse_model import ModelPreviousRunResponse
from .modeltrackstaterange_model import ModelTrackStateRange


@dataclass(kw_only=True)
class ModelTrackResponse:
    advanced_this_cycle: bool
    """Whether the player already took a step in the current cycle."""
    model: str
    """Challenge model. Valid values: cumulative, streak."""
    next_step: int
    """The step the next active cycle gives, 0 when the run is complete."""
    pending_break: ModelPendingBreakResponse | None = None
    """A streak break held until the missed cycles are recovered, the player restarts, or holdUntil passes."""
    previous_run: ModelPreviousRunResponse | None = None
    """The run before the current one, while one of its steps still has a reward to claim."""
    run: int
    """Run of the player, starting at 1. A new run starts after the last step when onTrackEnd is restart."""
    run_complete: bool
    """Whether the run has no step left."""
    states: list[ModelTrackStateRange]
    """State of the steps of the run, as ranges."""
    step: int
    """Steps done in the run."""
    streak: int | None = None
    """Consecutive cycles counted in the current streak; 0 once a cycle was missed (the next activity starts a new run)."""
    streak_at_risk: bool | None = None
    """Whether the streak resets if the current cycle ends without a step: the previous cycle counted and this one not yet."""
    total_steps: int
    """Steps of the track."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTrackResponse":
        return cls(
            advanced_this_cycle=d.get("advancedThisCycle"),
            model=d.get("model"),
            next_step=d.get("nextStep"),
            pending_break=ModelPendingBreakResponse.from_dict(d["pendingBreak"])
            if d.get("pendingBreak")
            else None,
            previous_run=ModelPreviousRunResponse.from_dict(d["previousRun"])
            if d.get("previousRun")
            else None,
            run=d.get("run"),
            run_complete=d.get("runComplete"),
            states=[ModelTrackStateRange.from_dict(x) for x in d.get("states") or []],
            step=d.get("step"),
            streak=d.get("streak"),
            streak_at_risk=d.get("streakAtRisk"),
            total_steps=d.get("totalSteps"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.advanced_this_cycle is not None:
            out["advancedThisCycle"] = self.advanced_this_cycle
        if self.model is not None:
            out["model"] = self.model
        if self.next_step is not None:
            out["nextStep"] = self.next_step
        if self.pending_break is not None:
            out["pendingBreak"] = self.pending_break.to_dict()
        if self.previous_run is not None:
            out["previousRun"] = self.previous_run.to_dict()
        if self.run is not None:
            out["run"] = self.run
        if self.run_complete is not None:
            out["runComplete"] = self.run_complete
        if self.states is not None:
            out["states"] = [x.to_dict() for x in self.states]
        if self.step is not None:
            out["step"] = self.step
        if self.streak is not None:
            out["streak"] = self.streak
        if self.streak_at_risk is not None:
            out["streakAtRisk"] = self.streak_at_risk
        if self.total_steps is not None:
            out["totalSteps"] = self.total_steps
        return out
