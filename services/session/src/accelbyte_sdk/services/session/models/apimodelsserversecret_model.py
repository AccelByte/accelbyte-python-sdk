# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsServerSecret:
    """Shared secret used for session authentication."""

    secret: str
    """Secret value used by the game server to authenticate session requests."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsServerSecret":
        return cls(
            secret=d.get("secret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.secret is not None:
            out["secret"] = self.secret
        return out
