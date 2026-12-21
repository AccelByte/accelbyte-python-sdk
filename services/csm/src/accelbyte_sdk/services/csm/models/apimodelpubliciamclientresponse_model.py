# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelPublicIAMClientResponse:
    client_id: str
    """OAuth client ID."""
    client_name: str
    """Display name of the OAuth client."""
    redirect_uri_list: list[str]
    """Allowed OAuth redirect URIs for the client."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelPublicIAMClientResponse":
        return cls(
            client_id=d.get("clientId"),
            client_name=d.get("clientName"),
            redirect_uri_list=d.get("redirectUriList", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_name is not None:
            out["clientName"] = self.client_name
        if self.redirect_uri_list is not None:
            out["redirectUriList"] = self.redirect_uri_list
        return out
