# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelSQLAppResponse:
    app_id: str
    """Unique identifier for the Extend app."""
    app_name: str
    """Name of the Extend app."""
    game_name: str
    """Game the app belongs to."""
    scenario: str
    """Integration scenario for the app."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSQLAppResponse":
        return cls(
            app_id=d.get("appId"),
            app_name=d.get("appName"),
            game_name=d.get("gameName"),
            scenario=d.get("scenario"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.game_name is not None:
            out["gameName"] = self.game_name
        if self.scenario is not None:
            out["scenario"] = self.scenario
        return out
