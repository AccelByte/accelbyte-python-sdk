# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonAvatarConfig:
    """Configuration for avatar URL validation."""

    allowed_prefixes: list[str]
    """List of allowed URL prefixes for avatar images."""
    prefer_regex: bool
    """Whether to use the regex pattern instead of the prefix list for validation."""
    regex: str
    """Regular expression pattern for validating avatar URLs."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonAvatarConfig":
        return cls(
            allowed_prefixes=d.get("allowedPrefixes", []),
            prefer_regex=d.get("preferRegex"),
            regex=d.get("regex"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_prefixes is not None:
            out["allowedPrefixes"] = self.allowed_prefixes
        if self.prefer_regex is not None:
            out["preferRegex"] = self.prefer_regex
        if self.regex is not None:
            out["regex"] = self.regex
        return out
