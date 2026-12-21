# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ChangeStatusItemRequest:
    """Request body for changing an item's publication status, with optional feature gate checks."""

    features_to_check: list[str] | None = None
    """Feature reference to check"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ChangeStatusItemRequest":
        return cls(
            features_to_check=d.get("featuresToCheck", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.features_to_check is not None:
            out["featuresToCheck"] = self.features_to_check
        return out
