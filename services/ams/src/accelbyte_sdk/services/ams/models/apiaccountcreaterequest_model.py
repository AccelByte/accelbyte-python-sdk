# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIAccountCreateRequest:
    """Request body for creating an AMS account."""

    name: str
    """Display name for the new AMS account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAccountCreateRequest":
        return cls(
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        return out
