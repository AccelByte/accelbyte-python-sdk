# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelIncreaseLimitFormV5Request:
    client_email: str
    preferred_limit_replica: int | None = None
    request_reason: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelIncreaseLimitFormV5Request":
        return cls(
            client_email=d.get("clientEmail"),
            preferred_limit_replica=d.get("preferredLimitReplica"),
            request_reason=d.get("requestReason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_email is not None:
            out["clientEmail"] = self.client_email
        if self.preferred_limit_replica is not None:
            out["preferredLimitReplica"] = self.preferred_limit_replica
        if self.request_reason is not None:
            out["requestReason"] = self.request_reason
        return out
