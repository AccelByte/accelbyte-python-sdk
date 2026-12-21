# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsConfigResponse:
    """UGC configuration key-value pair."""

    key: str
    """Configuration key name."""
    namespace: str
    """Namespace the configuration applies to."""
    value: str
    """Current value for the configuration key."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfigResponse":
        return cls(
            key=d.get("key"),
            namespace=d.get("namespace"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.key is not None:
            out["key"] = self.key
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.value is not None:
            out["value"] = self.value
        return out
