# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserInputValidationRequest:
    """Request to check user input fields before submission."""

    display_name: str | None = None
    """Display name value to check."""
    password: str | None = None
    """Password value to check."""
    unique_display_name: str | None = None
    """Unique display name value to check."""
    username: str | None = None
    """Username value to check."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserInputValidationRequest":
        return cls(
            display_name=d.get("displayName"),
            password=d.get("password"),
            unique_display_name=d.get("uniqueDisplayName"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.password is not None:
            out["password"] = self.password
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.username is not None:
            out["username"] = self.username
        return out
