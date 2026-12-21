# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeltrackstaterange_model import ModelTrackStateRange


@dataclass(kw_only=True)
class ModelPreviousRunResponse:
    run: int
    """The previous run."""
    states: list[ModelTrackStateRange]
    """State of the steps of the run, as ranges."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPreviousRunResponse":
        return cls(
            run=d.get("run"),
            states=[ModelTrackStateRange.from_dict(x) for x in d.get("states") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.run is not None:
            out["run"] = self.run
        if self.states is not None:
            out["states"] = [x.to_dict() for x in self.states]
        return out
