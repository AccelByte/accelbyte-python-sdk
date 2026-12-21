# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsconfig_model import ModelsConfig


@dataclass(kw_only=True)
class ModelsConfigList:
    """List of chat service configurations across namespaces."""

    configs: list[ModelsConfig]
    """List of namespace configurations."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfigList":
        return cls(
            configs=[ModelsConfig.from_dict(x) for x in d.get("configs") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.configs is not None:
            out["configs"] = [x.to_dict() for x in self.configs]
        return out
