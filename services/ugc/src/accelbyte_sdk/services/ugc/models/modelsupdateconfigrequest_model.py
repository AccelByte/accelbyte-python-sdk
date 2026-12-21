# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateConfigRequest:
    """Details for updating a UGC configuration value."""

    value: str
    """New configuration value to set."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateConfigRequest":
        return cls(
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.value is not None:
            out["value"] = self.value
        return out
