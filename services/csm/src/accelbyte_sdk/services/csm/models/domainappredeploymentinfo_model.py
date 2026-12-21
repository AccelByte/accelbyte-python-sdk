# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainappredeploymentdetail_model import DomainAppRedeploymentDetail


@dataclass(kw_only=True)
class DomainAppRedeploymentInfo:
    details: list[DomainAppRedeploymentDetail] | None = None
    should_redeploy: bool

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainAppRedeploymentInfo":
        return cls(
            details=[
                DomainAppRedeploymentDetail.from_dict(x) for x in d.get("details") or []
            ],
            should_redeploy=d.get("shouldRedeploy"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.details is not None:
            out["details"] = [x.to_dict() for x in self.details]
        if self.should_redeploy is not None:
            out["shouldRedeploy"] = self.should_redeploy
        return out
