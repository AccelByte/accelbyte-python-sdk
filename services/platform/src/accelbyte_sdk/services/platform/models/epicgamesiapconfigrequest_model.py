# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EpicGamesIAPConfigRequest:
    """Request to configure Epic Games IAP integration with a sandbox ID."""

    sandbox_id: str
    """Epic Games sandbox ID for the IAP integration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EpicGamesIAPConfigRequest":
        return cls(
            sandbox_id=d.get("sandboxId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        return out
