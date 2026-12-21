# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespacePublisherInfo:
    """Publisher namespace association info for a namespace."""

    publisher: bool | None = None
    """Inform whether the specified namespace is publisher namespace or not"""
    publisher_namespace: str | None = None
    """Name of publisher namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespacePublisherInfo":
        return cls(
            publisher=d.get("publisher"),
            publisher_namespace=d.get("publisherNamespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.publisher is not None:
            out["publisher"] = self.publisher
        if self.publisher_namespace is not None:
            out["publisherNamespace"] = self.publisher_namespace
        return out
