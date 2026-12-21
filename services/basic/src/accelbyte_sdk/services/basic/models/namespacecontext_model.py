# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceContext:
    """Contextual metadata for a namespace, including its associated publisher and studio namespaces."""

    namespace: str | None = None
    """Target namespace which need to get its context"""
    publisher_namespace: str | None = None
    """Publisher namespace associated with this namespace."""
    studio_namespace: str | None = None
    """Studio namespace, it will be empty when input namespace is publisher namespace"""
    type_: str | None = None
    """Input namespace type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceContext":
        return cls(
            namespace=d.get("namespace"),
            publisher_namespace=d.get("publisherNamespace"),
            studio_namespace=d.get("studioNamespace"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.publisher_namespace is not None:
            out["publisherNamespace"] = self.publisher_namespace
        if self.studio_namespace is not None:
            out["studioNamespace"] = self.studio_namespace
        if self.type_ is not None:
            out["type"] = self.type_
        return out
