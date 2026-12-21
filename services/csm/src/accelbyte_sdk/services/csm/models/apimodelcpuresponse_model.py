# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCPUResponse:
    """CPU resource configuration for the extend app."""

    cpu_limit: int | None = None
    """CPU allocation limit in millicores."""
    request_cpu: int
    """Requested CPU allocation in millicores."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCPUResponse":
        return cls(
            cpu_limit=d.get("cpuLimit"),
            request_cpu=d.get("requestCPU"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cpu_limit is not None:
            out["cpuLimit"] = self.cpu_limit
        if self.request_cpu is not None:
            out["requestCPU"] = self.request_cpu
        return out
