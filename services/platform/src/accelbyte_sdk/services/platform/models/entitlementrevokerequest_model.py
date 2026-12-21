# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementRevokeRequest:
    """A DTO object for revoke entitlement API call."""

    metadata: dict[str, Any] | None = None
    """Additional key-value data forwarded to AGS events. The system does not store this data in the database."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementRevokeRequest":
        return cls(
            metadata=d.get("metadata"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata
        return out
