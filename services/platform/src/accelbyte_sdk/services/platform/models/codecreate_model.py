# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CodeCreate:
    """A DTO object for creating codes API call."""

    batch_name: str | None = None
    """Batch name, can contain special character, should not start or end with whitespaces, min. 3, max. 60 characters"""
    code_value: str | None = None
    """Custom code value, allowed characters alpha numeric with length range from 6 to 20, only generate one custom code value if this codeValue is not null"""
    quantity: int | None = None
    """The quantity of codes to generate when not set custom code value."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CodeCreate":
        return cls(
            batch_name=d.get("batchName"),
            code_value=d.get("codeValue"),
            quantity=d.get("quantity"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.batch_name is not None:
            out["batchName"] = self.batch_name
        if self.code_value is not None:
            out["codeValue"] = self.code_value
        if self.quantity is not None:
            out["quantity"] = self.quantity
        return out
