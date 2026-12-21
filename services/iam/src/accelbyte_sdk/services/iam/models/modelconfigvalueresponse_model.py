# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelConfigValueResponse:
    """Configuration value for a namespace setting."""

    result: dict[str, Any]
    """Current value of the configuration setting."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelConfigValueResponse":
        return cls(
            result=d.get("result"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.result is not None:
            out["result"] = self.result
        return out
