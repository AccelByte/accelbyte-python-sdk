# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateappparamsAutoscalingRequest:
    target_cpu_utilization_percent: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateappparamsAutoscalingRequest":
        return cls(
            target_cpu_utilization_percent=d.get("targetCPUUtilizationPercent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.target_cpu_utilization_percent is not None:
            out["targetCPUUtilizationPercent"] = self.target_cpu_utilization_percent
        return out
