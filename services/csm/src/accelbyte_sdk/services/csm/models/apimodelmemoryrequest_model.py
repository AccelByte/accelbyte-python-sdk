# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelMemoryRequest:
    """Memory resource request for the extend app."""

    request_memory: int | None = None
    """Requested memory allocation in MiB."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelMemoryRequest":
        return cls(
            request_memory=d.get("requestMemory"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.request_memory is not None:
            out["requestMemory"] = self.request_memory
        return out
