# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExportStoreToCSVRequest:
    """Request to export store catalog data to CSV format."""

    catalog_type: str
    """Type of catalog to export. Valid values: APP, CATEGORY, ITEM, SECTION, VIEW."""
    fields_to_be_included: list[str] | None = None
    """Fields to include in the CSV output. When empty, includes all fields."""
    ids_to_be_exported: list[str] | None = None
    """IDs of the catalog entries to export. When empty, exports all entries of the catalog type."""
    store_id: str | None = None
    """Store to export. Defaults to the published store when not specified."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExportStoreToCSVRequest":
        return cls(
            catalog_type=d.get("catalogType"),
            fields_to_be_included=d.get("fieldsToBeIncluded", []),
            ids_to_be_exported=d.get("idsToBeExported", []),
            store_id=d.get("storeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.catalog_type is not None:
            out["catalogType"] = self.catalog_type
        if self.fields_to_be_included is not None:
            out["fieldsToBeIncluded"] = self.fields_to_be_included
        if self.ids_to_be_exported is not None:
            out["idsToBeExported"] = self.ids_to_be_exported
        if self.store_id is not None:
            out["storeId"] = self.store_id
        return out
