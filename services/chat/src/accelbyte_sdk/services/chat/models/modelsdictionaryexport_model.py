# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdictionaryexportitem_model import ModelsDictionaryExportItem


@dataclass(kw_only=True)
class ModelsDictionaryExport:
    """Exported profanity dictionary data."""

    dictionaries: list[ModelsDictionaryExportItem]
    """List of exported dictionary entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryExport":
        return cls(
            dictionaries=[
                ModelsDictionaryExportItem.from_dict(x)
                for x in d.get("dictionaries") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.dictionaries is not None:
            out["dictionaries"] = [x.to_dict() for x in self.dictionaries]
        return out
