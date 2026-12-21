# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiinstancetype_model import APIInstanceType


@dataclass(kw_only=True)
class APIInstanceTypesResponse:
    """List of available instance types."""

    available_instance_types: list[APIInstanceType]
    """Available instance types returned by the request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIInstanceTypesResponse":
        return cls(
            available_instance_types=[
                APIInstanceType.from_dict(x)
                for x in d.get("availableInstanceTypes") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_instance_types is not None:
            out["availableInstanceTypes"] = [
                x.to_dict() for x in self.available_instance_types
            ]
        return out
