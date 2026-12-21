# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNativeUserBlockResponse:
    """Result of a native platform blocked user sync operation for a single platform."""

    detail: str | None = None
    """Detail about the block result, such as an error message."""
    platform_id: str
    """Third-party platform identifier."""
    status: str
    """Status of the blocked user sync operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNativeUserBlockResponse":
        return cls(
            detail=d.get("detail"),
            platform_id=d.get("platformId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.detail is not None:
            out["detail"] = self.detail
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.status is not None:
            out["status"] = self.status
        return out
