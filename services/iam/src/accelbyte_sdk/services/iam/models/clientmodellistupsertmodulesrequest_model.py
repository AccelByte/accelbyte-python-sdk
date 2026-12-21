# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clientmodelpermissionsetupsertrequest_model import (
    ClientmodelPermissionSetUpsertRequest,
)


@dataclass(kw_only=True)
class ClientmodelListUpsertModulesRequest:
    """Request to upsert a list of permission modules."""

    modules: list[ClientmodelPermissionSetUpsertRequest]
    """Permission modules to upsert."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelListUpsertModulesRequest":
        return cls(
            modules=[
                ClientmodelPermissionSetUpsertRequest.from_dict(x)
                for x in d.get("modules") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.modules is not None:
            out["modules"] = [x.to_dict() for x in self.modules]
        return out
