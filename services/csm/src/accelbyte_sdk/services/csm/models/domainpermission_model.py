# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainPermission:
    action: str
    defined_in: str | None = None
    resource: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainPermission":
        return cls(
            action=d.get("action"),
            defined_in=d.get("definedIn"),
            resource=d.get("resource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.defined_in is not None:
            out["definedIn"] = self.defined_in
        if self.resource is not None:
            out["resource"] = self.resource
        return out
