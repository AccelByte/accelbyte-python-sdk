# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCreateDeploymentV5Response:
    deployment_id: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateDeploymentV5Response":
        return cls(
            deployment_id=d.get("deploymentId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deployment_id is not None:
            out["deploymentId"] = self.deployment_id
        return out
