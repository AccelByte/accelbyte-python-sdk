# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonban_model import AccountcommonBan


@dataclass(kw_only=True)
class AccountcommonBans:
    """Collection of ban entries."""

    bans: list[AccountcommonBan]
    """List of ban entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonBans":
        return cls(
            bans=[AccountcommonBan.from_dict(x) for x in d.get("bans") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bans is not None:
            out["bans"] = [x.to_dict() for x in self.bans]
        return out
