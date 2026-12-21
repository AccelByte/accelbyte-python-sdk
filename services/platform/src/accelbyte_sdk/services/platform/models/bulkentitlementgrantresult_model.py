# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementgrantresult_model import EntitlementGrantResult


@dataclass(kw_only=True)
class BulkEntitlementGrantResult:
    """Result of a bulk entitlement grant operation, split into succeeded and failed entries."""

    fail_list: list[EntitlementGrantResult] | None = None
    """Grant results for users whose entitlement grant failed."""
    status: str | None = None
    """Overall status of the bulk operation. Valid values: FAIL, PARTIAL_SUCCESS, SUCCESS."""
    success_list: list[EntitlementGrantResult] | None = None
    """Grant results for users whose entitlement grant succeeded."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkEntitlementGrantResult":
        return cls(
            fail_list=[
                EntitlementGrantResult.from_dict(x) for x in d.get("failList") or []
            ],
            status=d.get("status"),
            success_list=[
                EntitlementGrantResult.from_dict(x) for x in d.get("successList") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.fail_list is not None:
            out["failList"] = [x.to_dict() for x in self.fail_list]
        if self.status is not None:
            out["status"] = self.status
        if self.success_list is not None:
            out["successList"] = [x.to_dict() for x in self.success_list]
        return out
