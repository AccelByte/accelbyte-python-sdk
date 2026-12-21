# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clientmodelclienttemplate_model import ClientmodelClientTemplate


@dataclass(kw_only=True)
class ClientmodelListTemplatesResponse:
    """List of available client templates."""

    client_templates: list[ClientmodelClientTemplate]
    """List of client template entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelListTemplatesResponse":
        return cls(
            client_templates=[
                ClientmodelClientTemplate.from_dict(x)
                for x in d.get("clientTemplates") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_templates is not None:
            out["clientTemplates"] = [x.to_dict() for x in self.client_templates]
        return out
