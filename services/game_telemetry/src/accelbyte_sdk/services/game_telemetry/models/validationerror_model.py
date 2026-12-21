# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ValidationError:
    """A single field-level validation error describing what failed and where."""

    loc: list[str]
    """Path to the field that failed validation, represented as an ordered list of path segments."""
    msg: str
    """Human-readable message describing the validation failure."""
    type_: str
    """Machine-readable error type identifier for the validation failure."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ValidationError":
        return cls(
            loc=d.get("loc", []),
            msg=d.get("msg"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.loc is not None:
            out["loc"] = self.loc
        if self.msg is not None:
            out["msg"] = self.msg
        if self.type_ is not None:
            out["type"] = self.type_
        return out
