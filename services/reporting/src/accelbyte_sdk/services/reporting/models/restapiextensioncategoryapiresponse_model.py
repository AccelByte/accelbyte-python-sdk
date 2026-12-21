# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiExtensionCategoryAPIResponse:
    """Extension category record returned from the service."""

    extension_category: str
    """Extension sub-category identifier."""
    extension_category_name: str
    """Display name of the extension category."""
    service_source: str
    """Service source the extension category belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiExtensionCategoryAPIResponse":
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
