# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EpicGamesIAPConfigInfo:
    """Epic Games IAP configuration for a namespace, including the sandbox ID."""

    namespace: str
    """Game namespace"""
    sandbox_id: str | None = None
    """Epic games sandbox id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EpicGamesIAPConfigInfo":
        return cls(
            namespace=d.get("namespace"),
            sandbox_id=d.get("sandboxId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        return out
