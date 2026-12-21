# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelSaveAppConfigV5Response:
    config_id: str
    config_name: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSaveAppConfigV5Response":
        return cls(
            config_id=d.get("configId"),
            config_name=d.get("configName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.config_id is not None:
            out["configId"] = self.config_id
        if self.config_name is not None:
            out["configName"] = self.config_name
        return out
