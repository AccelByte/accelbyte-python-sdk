# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TestResult:
    """Result of a configuration test operation."""

    msg: str | None = None
    """Error message"""
    success: bool
    """Whether the configuration test passed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TestResult":
        return cls(
            msg=d.get("msg"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.msg is not None:
            out["msg"] = self.msg
        if self.success is not None:
            out["success"] = self.success
        return out
