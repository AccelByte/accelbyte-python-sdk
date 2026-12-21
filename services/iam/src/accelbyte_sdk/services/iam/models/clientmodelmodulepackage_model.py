# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClientmodelModulePackage:
    module_id: str
    package: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelModulePackage":
        return cls(
            module_id=d.get("moduleId"),
            package=d.get("package"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.module_id is not None:
            out["moduleId"] = self.module_id
        if self.package is not None:
            out["package"] = self.package
        return out
