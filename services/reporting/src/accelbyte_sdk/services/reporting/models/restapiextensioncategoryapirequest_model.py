# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiExtensionCategoryAPIRequest:
    """Request to register an extension category for custom reporting sub-categories."""

    extension_category: str
    """Report extension category, consist of custom services sub-category (eg. salesItem,challenge,etc)"""
    extension_category_name: str
    """Report extension category display name)"""
    service_source: str
    """Extension category service source (e.g. service source 'marketplace' for extension category 'salesItem')."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiExtensionCategoryAPIRequest":
        return cls(
            extension_category=d.get("extensionCategory"),
            extension_category_name=d.get("extensionCategoryName"),
            service_source=d.get("serviceSource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.extension_category_name is not None:
            out["extensionCategoryName"] = self.extension_category_name
        if self.service_source is not None:
            out["serviceSource"] = self.service_source
        return out
