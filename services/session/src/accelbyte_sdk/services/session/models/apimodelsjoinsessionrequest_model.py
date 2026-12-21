# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsJoinSessionRequest:
    password: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsJoinSessionRequest":
        return cls(
            password=d.get("password"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.password is not None:
            out["password"] = self.password
        return out
