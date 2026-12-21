# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsSetDSReadyRequest:
    """Request to signal that a dedicated server is ready to accept players."""

    ready: bool
    """Whether the dedicated server is ready to accept players. Set to true to mark the DS as ready."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsSetDSReadyRequest":
        return cls(
            ready=d.get("ready"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ready is not None:
            out["ready"] = self.ready
        return out
