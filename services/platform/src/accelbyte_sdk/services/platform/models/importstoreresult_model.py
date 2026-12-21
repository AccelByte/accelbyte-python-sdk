# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .importstoreerror_model import ImportStoreError
from .storeinfo_model import StoreInfo


@dataclass(kw_only=True)
class ImportStoreResult:
    """Result of a store import operation, including the imported store info and any errors encountered."""

    errors: list[ImportStoreError] | None = None
    """Errors encountered during the import, grouped by entity type."""
    store_info: StoreInfo | None = None
    """Summary of the imported store."""
    success: bool | None = None
    """Import result"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreResult":
        return cls(
            errors=[ImportStoreError.from_dict(x) for x in d.get("errors") or []],
            store_info=StoreInfo.from_dict(d["storeInfo"])
            if d.get("storeInfo")
            else None,
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.errors is not None:
            out["errors"] = [x.to_dict() for x in self.errors]
        if self.store_info is not None:
            out["storeInfo"] = self.store_info.to_dict()
        if self.success is not None:
            out["success"] = self.success
        return out
