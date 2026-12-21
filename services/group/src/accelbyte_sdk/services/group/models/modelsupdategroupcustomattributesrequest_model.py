# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateGroupCustomAttributesRequest:
    """Request body for updating the custom attributes of a group."""

    custom_attributes: dict[str, Any]
    """Updated custom key-value attributes for the group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateGroupCustomAttributesRequest":
        return cls(
            custom_attributes=d.get("customAttributes"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        return out
