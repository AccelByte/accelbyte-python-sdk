# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsAcquiringDS:
    created_at: str | None = None
    match_pool: str | None = None
    namespace: str | None = None
    region: str | None = None
    success: bool | None = None
    value: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsAcquiringDS":
        return cls(
            created_at=d.get("createdAt"),
            match_pool=d.get("matchPool"),
            namespace=d.get("namespace"),
            region=d.get("region"),
            success=d.get("success"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.region is not None:
            out["region"] = self.region
        if self.success is not None:
            out["success"] = self.success
        if self.value is not None:
            out["value"] = self.value
        return out
