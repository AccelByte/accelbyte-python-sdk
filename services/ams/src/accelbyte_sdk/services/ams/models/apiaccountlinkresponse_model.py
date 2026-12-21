# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiaccountlimits_model import APIAccountLimits


@dataclass(kw_only=True)
class APIAccountLinkResponse:
    """AMS account details returned after linking an account to a namespace."""

    limits: APIAccountLimits
    id_: str
    """Unique identifier for the AMS account."""
    name: str
    """Display name for the AMS account."""
    namespaces: list[str]
    """Namespaces associated with the AMS account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAccountLinkResponse":
        return cls(
            limits=APIAccountLimits.from_dict(d["Limits"]) if d.get("Limits") else None,
            id_=d.get("id"),
            name=d.get("name"),
            namespaces=d.get("namespaces", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.limits is not None:
            out["Limits"] = self.limits.to_dict()
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespaces is not None:
            out["namespaces"] = self.namespaces
        return out
