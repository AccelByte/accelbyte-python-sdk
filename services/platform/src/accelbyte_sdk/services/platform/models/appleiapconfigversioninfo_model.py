# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppleIAPConfigVersionInfo:
    """Current Apple IAP API version configured for the namespace."""

    version: str | None = None
    """Apple IAP API version. V2 supports subscription validation; V1 does not."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppleIAPConfigVersionInfo":
        return cls(
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.version is not None:
            out["version"] = self.version
        return out
