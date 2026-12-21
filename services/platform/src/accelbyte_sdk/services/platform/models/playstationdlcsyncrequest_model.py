# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayStationDLCSyncRequest:
    """Request to sync PlayStation DLC entitlements for a service label."""

    service_label: int | None = None
    """PlayStation service label to sync DLC entitlements for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlayStationDLCSyncRequest":
        return cls(
            service_label=d.get("serviceLabel"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.service_label is not None:
            out["serviceLabel"] = self.service_label
        return out
