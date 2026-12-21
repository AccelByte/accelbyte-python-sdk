# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserwithplatforminfo_model import ModelUserWithPlatformInfo


@dataclass(kw_only=True)
class ModelListBulkUserPlatformsResponse:
    """List of friends with their associated platform information."""

    data: list[ModelUserWithPlatformInfo]
    """Friend records including platform information."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelListBulkUserPlatformsResponse":
        return cls(
            data=[ModelUserWithPlatformInfo.from_dict(x) for x in d.get("data") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
