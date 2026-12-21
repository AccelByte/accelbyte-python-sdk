# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelAppConfigV5DataItem:
    apply_mask: bool | None = None
    config_id: str
    config_name: str
    config_type: str
    deployment_status: str
    description: str | None = None
    editable: bool
    is_hidden: bool
    source: str | None = None
    value: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppConfigV5DataItem":
        return cls(
            apply_mask=d.get("applyMask"),
            config_id=d.get("configId"),
            config_name=d.get("configName"),
            config_type=d.get("configType"),
            deployment_status=d.get("deploymentStatus"),
            description=d.get("description"),
            editable=d.get("editable"),
            is_hidden=d.get("isHidden"),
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
        if self.config_type is not None:
            out["configType"] = self.config_type
        if self.deployment_status is not None:
            out["deploymentStatus"] = self.deployment_status
        if self.description is not None:
            out["description"] = self.description
        if self.editable is not None:
            out["editable"] = self.editable
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.source is not None:
            out["source"] = self.source
        if self.value is not None:
            out["value"] = self.value
        return out
