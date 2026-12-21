# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIRegionConfig:
    """Per-region fleet scaling configuration."""

    buffer_size: int
    """Servers kept ready in the region buffer."""
    dynamic_buffer: bool
    """Whether the region buffer size adjusts dynamically."""
    max_server_count: int
    """Server limit for the region."""
    min_server_count: int
    """Server floor for the region."""
    region: str
    """Region these scaling settings apply to."""
    state: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIRegionConfig":
        return cls(
            buffer_size=d.get("bufferSize"),
            dynamic_buffer=d.get("dynamicBuffer"),
            max_server_count=d.get("maxServerCount"),
            min_server_count=d.get("minServerCount"),
            region=d.get("region"),
            state=d.get("state"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.buffer_size is not None:
            out["bufferSize"] = self.buffer_size
        if self.dynamic_buffer is not None:
            out["dynamicBuffer"] = self.dynamic_buffer
        if self.max_server_count is not None:
            out["maxServerCount"] = self.max_server_count
        if self.min_server_count is not None:
            out["minServerCount"] = self.min_server_count
        if self.region is not None:
            out["region"] = self.region
        if self.state is not None:
            out["state"] = self.state
        return out
