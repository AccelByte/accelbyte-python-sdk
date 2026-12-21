# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateTypeResponse:
    """Response returned after successfully creating a UGC content type."""

    id_: str
    """Unique identifier for the content type."""
    namespace: str
    """Namespace the content type belongs to."""
    parent_namespace: str
    """Parent namespace of the content type, used in cross-namespace scenarios."""
    subtype: list[str]
    """List of sub-type strings belonging to this content type."""
    type_: str
    """Name of the content type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateTypeResponse":
        return cls(
            id_=d.get("id"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            subtype=d.get("subtype", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.subtype is not None:
            out["subtype"] = self.subtype
        if self.type_ is not None:
            out["type"] = self.type_
        return out
