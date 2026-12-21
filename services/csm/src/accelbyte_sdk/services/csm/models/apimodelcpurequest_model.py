# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCPURequest:
    """CPU resource request for the extend app."""

    request_cpu: int
    """Requested CPU allocation in millicores."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCPURequest":
        return cls(
            request_cpu=d.get("requestCPU"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.request_cpu is not None:
            out["requestCPU"] = self.request_cpu
        return out
