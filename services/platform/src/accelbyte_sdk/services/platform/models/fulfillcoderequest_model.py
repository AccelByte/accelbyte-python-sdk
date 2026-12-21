# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulfillCodeRequest:
    """Request to redeem a fulfillment code on behalf of a user."""

    code: str
    """Campaign code"""
    language: str | None = None
    """Language tag for the request. Allowed formats: en, en-US."""
    region: str | None = None
    """Country value from ISO countries"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillCodeRequest":
        return cls(
            code=d.get("code"),
            language=d.get("language"),
            region=d.get("region"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.language is not None:
            out["language"] = self.language
        if self.region is not None:
            out["region"] = self.region
        return out
