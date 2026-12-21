# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelTagCreateRequest:
    """Request to create a new user tag."""

    tag_name: str
    """Name of the tag to create."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTagCreateRequest":
        return cls(
            tag_name=d.get("tagName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tag_name is not None:
            out["tagName"] = self.tag_name
        return out
