# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayStationDLCSyncMultiServiceLabelsRequest:
    """Request to sync PlayStation DLC entitlements across multiple service labels."""

    service_labels: list[int] | None = None
    """List of PlayStation service labels to sync DLC entitlements for."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "PlayStationDLCSyncMultiServiceLabelsRequest":
        return cls(
            service_labels=d.get("serviceLabels", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.service_labels is not None:
            out["serviceLabels"] = self.service_labels
        return out
