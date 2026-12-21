# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelTrackStateRange:
    from_: int
    """First step of the range."""
    state: str
    """Valid values: CLAIMED, READY_TO_CLAIM, IN_PROGRESS, UPCOMING."""
    to: int
    """Last step of the range."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTrackStateRange":
        return cls(
            from_=d.get("from"),
            state=d.get("state"),
            to=d.get("to"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.from_ is not None:
            out["from"] = self.from_
        if self.state is not None:
            out["state"] = self.state
        if self.to is not None:
            out["to"] = self.to
        return out
