# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPSNAppServerCredentials:
    """PlayStation Network app server credentials for native session synchronization."""

    client_id: str
    """PlayStation Network client ID for server-to-server authentication."""
    client_secret: str
    """PlayStation Network client secret for server-to-server authentication."""
    created_at: str
    """Timestamp of credential storage. Format: ISO 8601 (RFC 3339)."""
    created_by: str
    """AccelByte user ID of the administrator who stored the credentials."""
    scope: str
    """OAuth scope required for PlayStation Network session access."""
    updated_at: str
    """Timestamp when the credentials were last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPSNAppServerCredentials":
        return cls(
            client_id=d.get("clientId"),
            client_secret=d.get("clientSecret"),
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            scope=d.get("scope"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_secret is not None:
            out["clientSecret"] = self.client_secret
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.scope is not None:
            out["scope"] = self.scope
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
