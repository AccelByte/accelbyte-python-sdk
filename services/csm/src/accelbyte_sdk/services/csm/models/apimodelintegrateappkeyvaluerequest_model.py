# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelkeyvaluecredentialacknowledgements_model import (
    ApimodelKeyValueCredentialAcknowledgements,
)


@dataclass(kw_only=True)
class ApimodelIntegrateAppKeyValueRequest:
    acknowledgements: ApimodelKeyValueCredentialAcknowledgements
    password: str
    """Password for the integration credential."""
    resource_id: str
    """Unique identifier for the Key-Value cluster to integrate with."""
    username: str
    """Username for the integration credential."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelIntegrateAppKeyValueRequest":
        return cls(
            acknowledgements=ApimodelKeyValueCredentialAcknowledgements.from_dict(
                d["acknowledgements"]
            )
            if d.get("acknowledgements")
            else None,
            password=d.get("password"),
            resource_id=d.get("resourceId"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acknowledgements is not None:
            out["acknowledgements"] = self.acknowledgements.to_dict()
        if self.password is not None:
            out["password"] = self.password
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.username is not None:
            out["username"] = self.username
        return out
