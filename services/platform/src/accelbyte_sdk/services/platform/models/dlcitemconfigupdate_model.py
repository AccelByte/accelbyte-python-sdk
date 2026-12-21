# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dlcitem_model import DLCItem


@dataclass(kw_only=True)
class DLCItemConfigUpdate:
    """Request body for updating the DLC item configuration."""

    data: list[DLCItem] | None = None
    """Updated list of DLC item configurations."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DLCItemConfigUpdate":
        return cls(
            data=[DLCItem.from_dict(x) for x in d.get("data") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
