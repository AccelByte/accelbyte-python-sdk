# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CurrencyUpdate:
    """A DTO for update currency"""

    localization_descriptions: dict[str, str] | None = None
    """Description, key is language, value is description max length is 255"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CurrencyUpdate":
        return cls(
            localization_descriptions=d.get("localizationDescriptions"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.localization_descriptions is not None:
            out["localizationDescriptions"] = self.localization_descriptions
        return out
