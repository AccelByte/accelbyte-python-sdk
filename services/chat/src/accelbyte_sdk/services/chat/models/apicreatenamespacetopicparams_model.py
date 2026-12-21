# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APICreateNamespaceTopicParams:
    """Parameters for creating a namespace group topic."""

    description: str
    """Human-readable description of the topic."""
    name: str
    """Display name of the topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APICreateNamespaceTopicParams":
        return cls(
            description=d.get("description"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.name is not None:
            out["name"] = self.name
        return out
