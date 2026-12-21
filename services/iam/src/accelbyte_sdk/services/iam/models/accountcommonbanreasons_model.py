# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonbanreason_model import AccountcommonBanReason


@dataclass(kw_only=True)
class AccountcommonBanReasons:
    """Collection of available ban reasons."""

    reasons: list[AccountcommonBanReason]
    """List of available ban reason entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonBanReasons":
        return cls(
            reasons=[
                AccountcommonBanReason.from_dict(x) for x in d.get("reasons") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reasons is not None:
            out["reasons"] = [x.to_dict() for x in self.reasons]
        return out
