# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceTestingFlagUpdate:
    """A DTO object for updating namespace testing flag API call."""

    is_testing: bool
    """testing flag to indicate whether the namespace is for testing purposes"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceTestingFlagUpdate":
        return cls(
            is_testing=d.get("isTesting"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_testing is not None:
            out["isTesting"] = self.is_testing
        return out
