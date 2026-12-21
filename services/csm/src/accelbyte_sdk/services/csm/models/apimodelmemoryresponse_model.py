# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelMemoryResponse:
    """Memory resource configuration for the extend app."""

    memory_limit: int | None = None
    """Memory allocation limit in MiB."""
    request_memory: int | None = None
    """Requested memory allocation in MiB."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelMemoryResponse":
        return cls(
            memory_limit=d.get("memoryLimit"),
            request_memory=d.get("requestMemory"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.memory_limit is not None:
            out["memoryLimit"] = self.memory_limit
        if self.request_memory is not None:
            out["requestMemory"] = self.request_memory
        return out
