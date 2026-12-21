# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateStatusIntegrationConfigurationReq:
    """Request payload for updating the status of an integration configuration."""

    status: str
    """Target status to assign to the integration configuration."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsUpdateStatusIntegrationConfigurationReq":
        return cls(
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status is not None:
            out["status"] = self.status
        return out
