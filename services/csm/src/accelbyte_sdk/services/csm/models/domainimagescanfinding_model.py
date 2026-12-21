# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainImageScanFinding:
    description: str | None = None
    name: str
    severity: str
    uri: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainImageScanFinding":
        return cls(
            description=d.get("description"),
            name=d.get("name"),
            severity=d.get("severity"),
            uri=d.get("uri"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.name is not None:
            out["name"] = self.name
        if self.severity is not None:
            out["severity"] = self.severity
        if self.uri is not None:
            out["uri"] = self.uri
        return out
