# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelserrordetails_model import ModelsErrorDetails


@dataclass(kw_only=True)
class ModelsPSNEventResult:
    """Result returned for an individual PlayStation Network event submission."""

    error_detail: ModelsErrorDetails | None = None
    is_success: bool
    """Whether the service processed the event successfully."""
    third_party_user_id: str
    """Third-party platform identifier for the user associated with the event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPSNEventResult":
        return cls(
            error_detail=ModelsErrorDetails.from_dict(d["errorDetail"])
            if d.get("errorDetail")
            else None,
            is_success=d.get("isSuccess"),
            third_party_user_id=d.get("thirdPartyUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_detail is not None:
            out["errorDetail"] = self.error_detail.to_dict()
        if self.is_success is not None:
            out["isSuccess"] = self.is_success
        if self.third_party_user_id is not None:
            out["thirdPartyUserId"] = self.third_party_user_id
        return out
