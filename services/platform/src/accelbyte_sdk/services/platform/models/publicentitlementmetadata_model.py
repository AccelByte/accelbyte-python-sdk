# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PublicEntitlementMetadata:
    """Metadata associated with a public entitlement operation."""

    operation_source: str | None = None
    """Source operation that triggered this entitlement action."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PublicEntitlementMetadata":
        return cls(
            operation_source=d.get("operationSource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operation_source is not None:
            out["operationSource"] = self.operation_source
        return out
