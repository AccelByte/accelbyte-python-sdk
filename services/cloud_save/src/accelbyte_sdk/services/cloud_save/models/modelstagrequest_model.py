# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTagRequest:
    """Request body for creating a record tag."""

    tag: str
    """Tag value to create."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTagRequest":
        return cls(
            tag=d.get("tag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tag is not None:
            out["tag"] = self.tag
        return out
