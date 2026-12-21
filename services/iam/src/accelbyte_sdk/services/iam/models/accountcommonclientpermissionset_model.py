# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonpermissiongroup_model import AccountcommonPermissionGroup


@dataclass(kw_only=True)
class AccountcommonClientPermissionSet:
    """Permission set grouping module permissions with documentation."""

    doc_link: str
    """URL linking to the module permission documentation."""
    groups: list[AccountcommonPermissionGroup]
    """Permission groups in this set."""
    module: str
    """Module name for this permission set."""
    module_id: str
    """Unique identifier for the module."""
    package: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonClientPermissionSet":
        return cls(
            doc_link=d.get("docLink"),
            groups=[
                AccountcommonPermissionGroup.from_dict(x) for x in d.get("groups") or []
            ],
            module=d.get("module"),
            module_id=d.get("moduleId"),
            package=d.get("package"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.doc_link is not None:
            out["docLink"] = self.doc_link
        if self.groups is not None:
            out["groups"] = [x.to_dict() for x in self.groups]
        if self.module is not None:
            out["module"] = self.module
        if self.module_id is not None:
            out["moduleId"] = self.module_id
        if self.package is not None:
            out["package"] = self.package
        return out
