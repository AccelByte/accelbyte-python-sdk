# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateTypeRequest:
    """Details for creating a UGC content type with optional sub-types."""

    subtype: list[str]
    """List of sub-type strings belonging to this content type."""
    type_: str
    """Name of the content type to create."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateTypeRequest":
        return cls(
            subtype=d.get("subtype", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.subtype is not None:
            out["subtype"] = self.subtype
        if self.type_ is not None:
            out["type"] = self.type_
        return out
