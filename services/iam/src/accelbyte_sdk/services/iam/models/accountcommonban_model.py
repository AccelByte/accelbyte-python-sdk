# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommondescription_model import AccountcommonDescription


@dataclass(kw_only=True)
class AccountcommonBan:
    """Ban type and reason details."""

    ban: str
    """Ban type code."""
    description: str | None = None
    """Human-readable explanation of the ban."""
    descriptions: AccountcommonDescription | None = None
    type_: str
    """Ban category code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonBan":
        return cls(
            ban=d.get("ban"),
            description=d.get("description"),
            descriptions=AccountcommonDescription.from_dict(d["descriptions"])
            if d.get("descriptions")
            else None,
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban
        if self.description is not None:
            out["description"] = self.description
        if self.descriptions is not None:
            out["descriptions"] = self.descriptions.to_dict()
        if self.type_ is not None:
            out["type"] = self.type_
        return out
