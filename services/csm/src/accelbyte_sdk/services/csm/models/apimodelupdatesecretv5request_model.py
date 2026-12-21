# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelUpdateSecretV5Request:
    description: str | None = None
    value: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUpdateSecretV5Request":
        return cls(
            description=d.get("description"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.value is not None:
            out["value"] = self.value
        return out
