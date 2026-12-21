# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateTagResponse:
    """Response returned after successfully creating a UGC tag."""

    id_: str
    """Unique identifier for the tag."""
    namespace: str
    """Namespace the tag belongs to."""
    tag: str
    """The tag string value."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateTagResponse":
        return cls(
            id_=d.get("id"),
            namespace=d.get("namespace"),
            tag=d.get("tag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.tag is not None:
            out["tag"] = self.tag
        return out
