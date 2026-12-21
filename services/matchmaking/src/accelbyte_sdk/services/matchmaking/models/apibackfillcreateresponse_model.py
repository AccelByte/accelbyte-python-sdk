# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIBackfillCreateResponse:
    """Response returned after successfully creating a backfill ticket."""

    id_: str
    """Unique identifier of the created backfill ticket."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackfillCreateResponse":
        return cls(
            id_=d.get("id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        return out
