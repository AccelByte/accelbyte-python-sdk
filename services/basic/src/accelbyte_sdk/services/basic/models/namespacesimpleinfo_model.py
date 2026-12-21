# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceSimpleInfo:
    """Minimal namespace information containing only the display name."""

    display_name: str
    """Namespace display name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceSimpleInfo":
        return cls(
            display_name=d.get("displayName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        return out
