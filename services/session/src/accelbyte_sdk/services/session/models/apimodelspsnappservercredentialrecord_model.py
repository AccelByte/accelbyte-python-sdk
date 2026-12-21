# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsPSNAppServerCredentialRecord:
    """PlayStation Network app server credentials for session synchronization."""

    client_id: str
    """PlayStation Network client ID for server-to-server authentication."""
    client_secret: str
    """PlayStation Network client secret for server-to-server authentication."""
    scope: str
    """OAuth scope required for PlayStation Network session access."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPSNAppServerCredentialRecord":
        return cls(
            client_id=d.get("clientId"),
            client_secret=d.get("clientSecret"),
            scope=d.get("scope"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_secret is not None:
            out["clientSecret"] = self.client_secret
        if self.scope is not None:
            out["scope"] = self.scope
        return out
