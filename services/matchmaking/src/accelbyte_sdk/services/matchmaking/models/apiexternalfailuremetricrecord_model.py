# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIExternalFailureMetricRecord:
    """Record of an external flow failure metric for a match pool."""

    type_: str
    """The external failure category. Valid values: connectDS, getExternalDS."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIExternalFailureMetricRecord":
        return cls(
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.type_ is not None:
            out["type"] = self.type_
        return out
