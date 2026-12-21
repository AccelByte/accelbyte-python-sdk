# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .operationrequest_model import OperationRequest


@dataclass(kw_only=True)
class ActionRequest:
    """Represents the request to commit a chained trade action."""

    operations: list[OperationRequest] | None = None
    """List of operations to execute as part of this action."""
    user_id: str | None = None
    """AccelByte user ID submitting the action."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ActionRequest":
        return cls(
            operations=[
                OperationRequest.from_dict(x) for x in d.get("operations") or []
            ],
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operations is not None:
            out["operations"] = [x.to_dict() for x in self.operations]
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
