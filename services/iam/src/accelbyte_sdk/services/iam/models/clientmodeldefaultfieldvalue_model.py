# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clientmodeldefaultfieldvaluevalue_model import ClientmodelDefaultFieldValueValue


@dataclass(kw_only=True)
class ClientmodelDefaultFieldValue:
    """Default value for a named field in a client template."""

    field: str
    """Name of the field this default value applies to."""
    value: Any

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelDefaultFieldValue":
        return cls(
            field=d.get("field"),
            value=ClientmodelDefaultFieldValueValue.from_dict(d.get("value")),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.field is not None:
            out["field"] = self.field
        if self.value is not None:
            out["value"] = (
                self.value.to_dict() if hasattr(self.value, "to_dict") else self.value
            )
        return out
