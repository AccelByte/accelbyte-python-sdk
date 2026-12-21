# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAsyncProcessDSRequest:
    """Configuration for asynchronous dedicated server request processing."""

    async_: bool | None = None
    """Whether the service processes DS requests asynchronously. Defaults to false."""
    timeout: int | None = None
    """Timeout in seconds for asynchronous DS request processing."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAsyncProcessDSRequest":
        return cls(
            async_=d.get("async"),
            timeout=d.get("timeout"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.async_ is not None:
            out["async"] = self.async_
        if self.timeout is not None:
            out["timeout"] = self.timeout
        return out
