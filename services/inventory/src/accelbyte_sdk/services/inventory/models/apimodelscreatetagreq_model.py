# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsCreateTagReq:
    """Request body for creating a tag."""

    name: str
    """Unique name of the tag to create."""
    owner: str
    """Owner scope of the tag. Valid values are `CLIENT` and `SERVER`."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsCreateTagReq":
        return cls(
            name=d.get("name"),
            owner=d.get("owner"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.owner is not None:
            out["owner"] = self.owner
        return out
