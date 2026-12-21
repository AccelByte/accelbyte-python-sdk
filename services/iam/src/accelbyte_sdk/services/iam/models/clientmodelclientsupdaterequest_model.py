# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clientmodelclientupdatev3request_model import ClientmodelClientUpdateV3Request


@dataclass(kw_only=True)
class ClientmodelClientsUpdateRequest:
    """Batch update request for OAuth clients."""

    client_ids: list[str]
    """Required and max count is 50"""
    client_update_request: ClientmodelClientUpdateV3Request

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelClientsUpdateRequest":
        return cls(
            client_ids=d.get("clientIds", []),
            client_update_request=ClientmodelClientUpdateV3Request.from_dict(
                d["clientUpdateRequest"]
            )
            if d.get("clientUpdateRequest")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_ids is not None:
            out["clientIds"] = self.client_ids
        if self.client_update_request is not None:
            out["clientUpdateRequest"] = self.client_update_request.to_dict()
        return out
