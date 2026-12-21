# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceCreate:
    """Namespace creation details, including the namespace identifier and display name."""

    display_name: str
    """User-facing name displayed in the console and documentation."""
    is_testing: bool | None = None
    """flag to indicate whether the namespace is for testing purposes. In multi-tenant mode, only applicable for studio namespaces"""
    namespace: str
    """Namespace identifier. Only alphanumeric characters allowed. Converted to lowercase on creation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceCreate":
        return cls(
            display_name=d.get("displayName"),
            is_testing=d.get("isTesting"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.is_testing is not None:
            out["isTesting"] = self.is_testing
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
