# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelBulkFriendsResponse:
    """Result of a bulk friend operation indicating how many records the operation affected."""

    rows_affected: int
    """Number of friend records created or deleted."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBulkFriendsResponse":
        return cls(
            rows_affected=d.get("rowsAffected"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.rows_affected is not None:
            out["rowsAffected"] = self.rows_affected
        return out
