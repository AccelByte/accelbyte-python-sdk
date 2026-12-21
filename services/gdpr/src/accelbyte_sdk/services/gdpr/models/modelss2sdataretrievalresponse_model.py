# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsS2SDataRetrievalResponse:
    """Confirmation of a submitted S2S personal data retrieval request, including the assigned request ID."""

    namespace: str
    """Namespace the data retrieval request belongs to."""
    request_date: str
    """Timestamp of the data retrieval request submission. Format: ISO 8601."""
    request_id: str
    """Unique identifier for the data retrieval request."""
    user_id: str
    """AccelByte user ID of the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsS2SDataRetrievalResponse":
        return cls(
            namespace=d.get("namespace"),
            request_date=d.get("requestDate"),
            request_id=d.get("requestId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.request_date is not None:
            out["requestDate"] = self.request_date
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
