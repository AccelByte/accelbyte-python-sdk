# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkGetPlayerRecordsRequest:
    """Bulk fetch request for player records."""

    keys: list[str]
    """Record keys to retrieve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkGetPlayerRecordsRequest":
        return cls(
            keys=d.get("keys", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.keys is not None:
            out["keys"] = self.keys
        return out
