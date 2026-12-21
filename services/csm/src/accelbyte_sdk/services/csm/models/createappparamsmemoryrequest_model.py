# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateappparamsMemoryRequest:
    request_memory: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateappparamsMemoryRequest":
        return cls(
            request_memory=d.get("requestMemory"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.request_memory is not None:
            out["requestMemory"] = self.request_memory
        return out
