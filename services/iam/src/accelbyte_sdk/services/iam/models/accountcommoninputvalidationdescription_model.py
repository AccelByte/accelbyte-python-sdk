# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonInputValidationDescription:
    """Localized validation description for an input field."""

    language: str
    """Language code for this description entry."""
    message: list[str]
    """Localized text describing the validation rule."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonInputValidationDescription":
        return cls(
            language=d.get("language"),
            message=d.get("message", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.language is not None:
            out["language"] = self.language
        if self.message is not None:
            out["message"] = self.message
        return out
