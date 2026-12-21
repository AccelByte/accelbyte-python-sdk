# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkOperationResult:
    """Result of a bulk data operation, reporting the number of affected records."""

    affected: int | None = None
    """Number of records affected by the bulk operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkOperationResult":
        return cls(
            affected=d.get("affected"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected is not None:
            out["affected"] = self.affected
        return out
