# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelNotificationType:
    subcription_id: str
    type_: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelNotificationType":
        return cls(
            subcription_id=d.get("subcriptionID"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.subcription_id is not None:
            out["subcriptionID"] = self.subcription_id
        if self.type_ is not None:
            out["type"] = self.type_
        return out
