# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonprofileupdateconfig_model import AccountcommonProfileUpdateConfig


@dataclass(kw_only=True)
class ModelSimpleProfileUpdateStrategyConfigs:
    """Profile field update strategy with allowed frequency and timing constraints."""

    config: AccountcommonProfileUpdateConfig | None = None
    """Applies only when type is `limited`."""
    created_at: str
    """Strategy creation timestamp, in ISO 8601 (RFC 3339) format."""
    field: str
    """Allow value [dob, username, display_name, country]"""
    type_: str
    """Update frequency strategy. Valid values: initial_only, limited, unlimited."""
    updated_at: str
    """Timestamp when the strategy was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSimpleProfileUpdateStrategyConfigs":
        return cls(
            config=AccountcommonProfileUpdateConfig.from_dict(d["config"])
            if d.get("config")
            else None,
            created_at=d.get("createdAt"),
            field=d.get("field"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.config is not None:
            out["config"] = self.config.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.field is not None:
            out["field"] = self.field
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
