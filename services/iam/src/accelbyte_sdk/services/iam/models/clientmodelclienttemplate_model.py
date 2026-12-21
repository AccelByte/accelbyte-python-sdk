# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonclientmodulepermission_model import (
    AccountcommonClientModulePermission,
)
from .clientmodeldefaultfieldvalue_model import ClientmodelDefaultFieldValue


@dataclass(kw_only=True)
class ClientmodelClientTemplate:
    """Template defining default values and required fields for OAuth client creation."""

    basic_required_permissions: list[AccountcommonClientModulePermission]
    """Permissions required for the client template."""
    default_values: list[ClientmodelDefaultFieldValue]
    """Default field values applied when creating a client from this template."""
    description: str
    """Human-readable description of the client template."""
    id_: str
    """Unique identifier for the template."""
    package: str
    required_fields: list[str]
    """Fields required when creating a client from this template."""
    type_: str
    """Template type category."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelClientTemplate":
        return cls(
            basic_required_permissions=[
                AccountcommonClientModulePermission.from_dict(x)
                for x in d.get("basicRequiredPermissions") or []
            ],
            default_values=[
                ClientmodelDefaultFieldValue.from_dict(x)
                for x in d.get("defaultValues") or []
            ],
            description=d.get("description"),
            id_=d.get("id"),
            package=d.get("package"),
            required_fields=d.get("requiredFields", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.basic_required_permissions is not None:
            out["basicRequiredPermissions"] = [
                x.to_dict() for x in self.basic_required_permissions
            ]
        if self.default_values is not None:
            out["defaultValues"] = [x.to_dict() for x in self.default_values]
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.package is not None:
            out["package"] = self.package
        if self.required_fields is not None:
            out["requiredFields"] = self.required_fields
        if self.type_ is not None:
            out["type"] = self.type_
        return out
