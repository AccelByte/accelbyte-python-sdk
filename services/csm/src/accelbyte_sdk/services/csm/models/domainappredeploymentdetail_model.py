# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainAppRedeploymentDetail:
    message: str | None = None
    reason_id: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainAppRedeploymentDetail":
        return cls(
            message=d.get("message"),
            reason_id=d.get("reasonId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message is not None:
            out["message"] = self.message
        if self.reason_id is not None:
            out["reasonId"] = self.reason_id
        return out
