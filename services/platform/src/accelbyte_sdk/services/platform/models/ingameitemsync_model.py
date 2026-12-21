# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class InGameItemSync:
    """Mapping from a platform in-game item to an AGS store item in a target namespace."""

    category_path: str
    """The new category path for the synced item, A path separated by '/', will not show in store if it set to blank"""
    target_item_id: str
    """[Going to deprecate] Item id in game namespace"""
    target_namespace: str
    """Game namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "InGameItemSync":
        return cls(
            category_path=d.get("categoryPath"),
            target_item_id=d.get("targetItemId"),
            target_namespace=d.get("targetNamespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.target_item_id is not None:
            out["targetItemId"] = self.target_item_id
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        return out
