# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordRequestDetail:
    """Player record update detail for a bulk operation, containing the record key and new value."""

    key: str
    """Player record identifier"""
    value: dict[str, Any]
    """Player record data, should be in valid json format"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsBulkUpdatePlayerRecordRequestDetail":
        return cls(
            key=d.get("key"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.key is not None:
            out["key"] = self.key
        if self.value is not None:
            out["value"] = self.value
        return out
