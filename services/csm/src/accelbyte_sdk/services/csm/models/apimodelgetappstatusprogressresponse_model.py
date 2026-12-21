# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelappstatusprogressstep_model import ApimodelAppStatusProgressStep


@dataclass(kw_only=True)
class ApimodelGetAppStatusProgressResponse:
    app_id: str
    app_name: str
    operation_id: str
    steps: list[ApimodelAppStatusProgressStep]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelGetAppStatusProgressResponse":
        return cls(
            app_id=d.get("app_id"),
            app_name=d.get("app_name"),
            operation_id=d.get("operation_id"),
            steps=[
                ApimodelAppStatusProgressStep.from_dict(x) for x in d.get("steps") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["app_id"] = self.app_id
        if self.app_name is not None:
            out["app_name"] = self.app_name
        if self.operation_id is not None:
            out["operation_id"] = self.operation_id
        if self.steps is not None:
            out["steps"] = [x.to_dict() for x in self.steps]
        return out
