# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ValidationDescription:
    """Localized validation rule description."""

    language: str
    """BCP 47 language tag for the localized message."""
    message: list[str]
    """Localized validation error message strings."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ValidationDescription":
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
