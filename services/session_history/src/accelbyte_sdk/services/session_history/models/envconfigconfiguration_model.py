# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EnvconfigConfiguration:
    session_deletion_grace_period: int | None = None
    """in nano seconds"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EnvconfigConfiguration":
        return cls(
            session_deletion_grace_period=d.get("SESSION_DELETION_GRACE_PERIOD"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.session_deletion_grace_period is not None:
            out["SESSION_DELETION_GRACE_PERIOD"] = self.session_deletion_grace_period
        return out
