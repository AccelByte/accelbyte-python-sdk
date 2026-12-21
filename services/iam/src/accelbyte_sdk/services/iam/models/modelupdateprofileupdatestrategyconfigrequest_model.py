# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonprofileupdateconfig_model import AccountcommonProfileUpdateConfig


@dataclass(kw_only=True)
class ModelUpdateProfileUpdateStrategyConfigRequest:
    """Request to update the profile field update strategy configuration."""

    config: AccountcommonProfileUpdateConfig | None = None
    """Applies only when type is `limited`."""
    type_: str | None = None
    """Update frequency strategy. Valid values: initial_only, limited, unlimited."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelUpdateProfileUpdateStrategyConfigRequest":
        return cls(
            config=AccountcommonProfileUpdateConfig.from_dict(d["config"])
            if d.get("config")
            else None,
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.config is not None:
            out["config"] = self.config.to_dict()
        if self.type_ is not None:
            out["type"] = self.type_
        return out
