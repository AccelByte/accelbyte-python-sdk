# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelUpdateAppConfigV5Response:
    apply_mask: bool | None = None
    config_id: str
    config_name: str
    description: str | None = None
    source: str | None = None
    value: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUpdateAppConfigV5Response":
        return cls(
            apply_mask=d.get("applyMask"),
            config_id=d.get("configId"),
            config_name=d.get("configName"),
            description=d.get("description"),
            source=d.get("source"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.apply_mask is not None:
            out["applyMask"] = self.apply_mask
        if self.config_id is not None:
            out["configId"] = self.config_id
        if self.config_name is not None:
            out["configName"] = self.config_name
        if self.description is not None:
            out["description"] = self.description
        if self.source is not None:
            out["source"] = self.source
        if self.value is not None:
            out["value"] = self.value
        return out
