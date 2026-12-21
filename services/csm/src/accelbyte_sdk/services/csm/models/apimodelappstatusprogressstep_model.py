# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelAppStatusProgressStep:
    finished_at: str | None = None
    started_at: str | None = None
    status: str
    status_message: str | None = None
    step: str
    step_order: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppStatusProgressStep":
        return cls(
            finished_at=d.get("finished_at"),
            started_at=d.get("started_at"),
            status=d.get("status"),
            status_message=d.get("status_message"),
            step=d.get("step"),
            step_order=d.get("step_order"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.finished_at is not None:
            out["finished_at"] = self.finished_at
        if self.started_at is not None:
            out["started_at"] = self.started_at
        if self.status is not None:
            out["status"] = self.status
        if self.status_message is not None:
            out["status_message"] = self.status_message
        if self.step is not None:
            out["step"] = self.step
        if self.step_order is not None:
            out["step_order"] = self.step_order
        return out
