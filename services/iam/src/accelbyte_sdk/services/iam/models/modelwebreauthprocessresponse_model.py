# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modellinkrequestresponse_model import ModelLinkRequestResponse


@dataclass(kw_only=True)
class ModelWebReauthProcessResponse:
    gdpr_token: str | None = None
    """Populated only for operation=GDPR, when it succeeded and the service returns the token too (GDPR_TOKEN_RESPONSE_ENABLED). The short-lived gdpr_token, to send in the GDPR-Token header of the headless GDPR requests when the browser does not send the gdpr_token cookie."""
    link_response: ModelLinkRequestResponse | None = None
    """Populated only for operation=LINK. Contains platform linking details."""
    operation: str
    """Operation type for this re-auth request. Enum: LINK, GDPR"""
    status: str
    """Enum: SUCCESS, PENDING, FAILED"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelWebReauthProcessResponse":
        return cls(
            gdpr_token=d.get("gdprToken"),
            link_response=ModelLinkRequestResponse.from_dict(d["linkResponse"])
            if d.get("linkResponse")
            else None,
            operation=d.get("operation"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.gdpr_token is not None:
            out["gdprToken"] = self.gdpr_token
        if self.link_response is not None:
            out["linkResponse"] = self.link_response.to_dict()
        if self.operation is not None:
            out["operation"] = self.operation
        if self.status is not None:
            out["status"] = self.status
        return out
