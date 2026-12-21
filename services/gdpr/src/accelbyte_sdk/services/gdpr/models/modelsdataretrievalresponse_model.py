# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDataRetrievalResponse:
    """Personal data retrieval request confirmation with namespace and user details."""

    namespace: str
    """Namespace the request belongs to."""
    request_date: str
    """Timestamp of the personal data request. Format: ISO 8601."""
    user_id: str
    """AccelByte user ID of the requesting user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDataRetrievalResponse":
        return cls(
            namespace=d.get("Namespace"),
            request_date=d.get("RequestDate"),
            user_id=d.get("UserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.request_date is not None:
            out["RequestDate"] = self.request_date
        if self.user_id is not None:
            out["UserID"] = self.user_id
        return out
