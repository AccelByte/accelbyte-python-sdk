# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBatchQueryUserAchievementRequest:
    codes: list[str]
    status: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBatchQueryUserAchievementRequest":
        return cls(
            codes=d.get("codes", []),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.codes is not None:
            out["codes"] = self.codes
        if self.status is not None:
            out["status"] = self.status
        return out
