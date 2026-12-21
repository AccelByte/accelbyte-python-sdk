# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelListAppsV5Request:
    app_names: list[str] | None = None
    app_statuses: list[str] | None = None
    fuzzy_app_name: str | None = None
    scenario: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelListAppsV5Request":
        return cls(
            app_names=d.get("appNames", []),
            app_statuses=d.get("appStatuses", []),
            fuzzy_app_name=d.get("fuzzyAppName"),
            scenario=d.get("scenario"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_names is not None:
            out["appNames"] = self.app_names
        if self.app_statuses is not None:
            out["appStatuses"] = self.app_statuses
        if self.fuzzy_app_name is not None:
            out["fuzzyAppName"] = self.fuzzy_app_name
        if self.scenario is not None:
            out["scenario"] = self.scenario
        return out
