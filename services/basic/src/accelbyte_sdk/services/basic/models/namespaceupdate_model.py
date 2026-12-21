# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceUpdate:
    """Namespace update with a new display name."""

    display_name: str
    """New user-facing name for the namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceUpdate":
        return cls(
            display_name=d.get("displayName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        return out
