# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelappuiresponse_model import ApimodelAppUIResponse


@dataclass(kw_only=True)
class ApimodelUploadFileResponse:
    app_ui: ApimodelAppUIResponse

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUploadFileResponse":
        return cls(
            app_ui=ApimodelAppUIResponse.from_dict(d["appUI"])
            if d.get("appUI")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_ui is not None:
            out["appUI"] = self.app_ui.to_dict()
        return out
