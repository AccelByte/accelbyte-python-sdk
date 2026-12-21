# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentDomainWhitelistConfigInfo:
    """Payment callback domain allowlist configuration for a namespace."""

    domains: list[str]
    """List of allowed payment callback domains."""
    namespace: str
    """Game namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentDomainWhitelistConfigInfo":
        return cls(
            domains=d.get("domains", []),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.domains is not None:
            out["domains"] = self.domains
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
