# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .importstoreappinfo_model import ImportStoreAppInfo
from .importstorecategoryinfo_model import ImportStoreCategoryInfo
from .importerrordetails_model import ImportErrorDetails
from .importstoreiteminfo_model import ImportStoreItemInfo
from .importstoresectioninfo_model import ImportStoreSectionInfo
from .importstoreviewinfo_model import ImportStoreViewInfo


@dataclass(kw_only=True)
class ImportStoreError:
    """Collection of import errors grouped by store entity type (app, category, item, section, view)."""

    app: ImportStoreAppInfo | None = None
    """Import errors relating to app items."""
    category: ImportStoreCategoryInfo | None = None
    """Import errors relating to categories."""
    errors: list[ImportErrorDetails] | None = None
    """Top-level import errors not specific to a single entity type."""
    item: ImportStoreItemInfo | None = None
    """Import errors relating to store items."""
    section: ImportStoreSectionInfo | None = None
    """Import errors relating to store sections."""
    type_: str | None = None
    """Type of import store error."""
    view: ImportStoreViewInfo | None = None
    """Import errors relating to store views."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreError":
        return cls(
            app=ImportStoreAppInfo.from_dict(d["app"]) if d.get("app") else None,
            category=ImportStoreCategoryInfo.from_dict(d["category"])
            if d.get("category")
            else None,
            errors=[ImportErrorDetails.from_dict(x) for x in d.get("errors") or []],
            item=ImportStoreItemInfo.from_dict(d["item"]) if d.get("item") else None,
            section=ImportStoreSectionInfo.from_dict(d["section"])
            if d.get("section")
            else None,
            type_=d.get("type"),
            view=ImportStoreViewInfo.from_dict(d["view"]) if d.get("view") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app is not None:
            out["app"] = self.app.to_dict()
        if self.category is not None:
            out["category"] = self.category.to_dict()
        if self.errors is not None:
            out["errors"] = [x.to_dict() for x in self.errors]
        if self.item is not None:
            out["item"] = self.item.to_dict()
        if self.section is not None:
            out["section"] = self.section.to_dict()
        if self.type_ is not None:
            out["type"] = self.type_
        if self.view is not None:
            out["view"] = self.view.to_dict()
        return out
