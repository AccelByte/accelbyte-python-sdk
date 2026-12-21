# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdatePasswordRequest:
    new_password: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdatePasswordRequest":
        return cls(
            new_password=d.get("newPassword"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.new_password is not None:
            out["newPassword"] = self.new_password
        return out
