# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .importstoreerror_model import ImportStoreError


@dataclass(kw_only=True)
class ImportStoreHistoryInfo:
    """Record of a single store import operation, including format, timestamp, and target store."""

    created_at: str
    """Timestamp when the import was performed. Format: ISO 8601."""
    errors: list[ImportStoreError] | None = None
    """A list of errors if failed"""
    id_: str
    """History id"""
    import_file_format: str
    """File format used for the import (e.g. JSON, CSV)."""
    initiated_by: str
    """Who create this history"""
    namespace: str
    """Game namespace."""
    note: str | None = None
    """Optional note"""
    store_id: str
    """Unique identifier for the destination store."""
    success: bool
    """Whether the request is success"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreHistoryInfo":
        return cls(
            created_at=d.get("createdAt"),
            errors=[ImportStoreError.from_dict(x) for x in d.get("errors") or []],
            id_=d.get("id"),
            import_file_format=d.get("importFileFormat"),
            initiated_by=d.get("initiatedBy"),
            namespace=d.get("namespace"),
            note=d.get("note"),
            store_id=d.get("storeId"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.errors is not None:
            out["errors"] = [x.to_dict() for x in self.errors]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.import_file_format is not None:
            out["importFileFormat"] = self.import_file_format
        if self.initiated_by is not None:
            out["initiatedBy"] = self.initiated_by
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.note is not None:
            out["note"] = self.note
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.success is not None:
            out["success"] = self.success
        return out
