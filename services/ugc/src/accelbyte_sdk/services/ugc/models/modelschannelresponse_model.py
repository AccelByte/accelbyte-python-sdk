# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChannelResponse:
    """Channel details returned from channel operations."""

    id_: str
    """Unique identifier for the channel."""
    name: str
    """Name of the channel."""
    namespace: str
    """Namespace the channel belongs to."""
    parent_namespace: str | None = None
    """Parent namespace of the channel."""
    user_id: str
    """AccelByte user ID of the channel owner."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChannelResponse":
        return cls(
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
