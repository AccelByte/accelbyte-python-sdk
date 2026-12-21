# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TicketBoothID:
    """Identifier for a ticket booth, including its ID and type."""

    id_: str
    """Unique identifier for the ticket booth."""
    type_: str
    """Type of ticket booth. Valid values: CAMPAIGN, KEYGROUP."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TicketBoothID":
        return cls(
            id_=d.get("id"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.type_ is not None:
            out["type"] = self.type_
        return out
