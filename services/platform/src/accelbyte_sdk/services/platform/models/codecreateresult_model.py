# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CodeCreateResult:
    """Result of a batch code generation operation, reporting the number of codes created."""

    num_created: int
    """Number of redemption codes created in this batch."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CodeCreateResult":
        return cls(
            num_created=d.get("numCreated"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.num_created is not None:
            out["numCreated"] = self.num_created
        return out
