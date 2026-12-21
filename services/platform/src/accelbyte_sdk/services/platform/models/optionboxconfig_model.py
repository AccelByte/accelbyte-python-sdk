# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .boxitem_model import BoxItem


@dataclass(kw_only=True)
class OptionBoxConfig:
    """Option box configuration specifying the selectable items a user may choose from."""

    box_items: list[BoxItem] | None = None
    """Option box items"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OptionBoxConfig":
        return cls(
            box_items=[BoxItem.from_dict(x) for x in d.get("boxItems") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.box_items is not None:
            out["boxItems"] = [x.to_dict() for x in self.box_items]
        return out
