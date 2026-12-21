# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelListDeploymentsV5Request:
    app_ids: list[str] | None = None
    deployment_ids: list[str] | None = None
    statuses: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelListDeploymentsV5Request":
        return cls(
            app_ids=d.get("appIds", []),
            deployment_ids=d.get("deploymentIds", []),
            statuses=d.get("statuses", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_ids is not None:
            out["appIds"] = self.app_ids
        if self.deployment_ids is not None:
            out["deploymentIds"] = self.deployment_ids
        if self.statuses is not None:
            out["statuses"] = self.statuses
        return out
