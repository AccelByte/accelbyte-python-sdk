# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelstotalactivesession_model import ApimodelsTotalActiveSession


@dataclass(kw_only=True)
class ApimodelsXRayTotalActiveSessionQueryResponse:
    current_active_session: int
    data: list[ApimodelsTotalActiveSession]

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsXRayTotalActiveSessionQueryResponse":
        return cls(
            current_active_session=d.get("currentActiveSession"),
            data=[
                ApimodelsTotalActiveSession.from_dict(x) for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_active_session is not None:
            out["currentActiveSession"] = self.current_active_session
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
