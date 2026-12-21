# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPlayerRecordConcurrentUpdateResponse:
    """Response returned after a successful OCC player record update, containing the new `updatedAt` timestamp."""

    updated_at: str
    """Precondition for concurrent request, required for making the concurrent request"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsPlayerRecordConcurrentUpdateResponse":
        return cls(
            updated_at=d.get("updated_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
