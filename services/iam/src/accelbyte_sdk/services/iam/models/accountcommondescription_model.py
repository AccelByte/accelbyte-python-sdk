# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonDescription:
    """Localized description text in several languages."""

    en_us: str
    """English (US) description text."""
    zh_cn: str
    """Simplified Chinese description text."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonDescription":
        return cls(
            en_us=d.get("en-US"),
            zh_cn=d.get("zh-CN"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.en_us is not None:
            out["en-US"] = self.en_us
        if self.zh_cn is not None:
            out["zh-CN"] = self.zh_cn
        return out
