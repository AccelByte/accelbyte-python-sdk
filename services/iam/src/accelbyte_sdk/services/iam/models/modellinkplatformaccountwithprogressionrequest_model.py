# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelLinkPlatformAccountWithProgressionRequest:
    """Request to link a platform account and merge game progression."""

    chosen_namespaces: list[str]
    """Namespaces to merge game progression from."""
    request_id: str
    """Unique identifier for the link progression request."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelLinkPlatformAccountWithProgressionRequest":
        return cls(
            chosen_namespaces=d.get("chosenNamespaces", []),
            request_id=d.get("requestId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chosen_namespaces is not None:
            out["chosenNamespaces"] = self.chosen_namespaces
        if self.request_id is not None:
            out["requestId"] = self.request_id
        return out
