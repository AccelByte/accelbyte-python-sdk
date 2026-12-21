# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainExposedService:
    host: str
    name: str
    port: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainExposedService":
        return cls(
            host=d.get("host"),
            name=d.get("name"),
            port=d.get("port"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.host is not None:
            out["host"] = self.host
        if self.name is not None:
            out["name"] = self.name
        if self.port is not None:
            out["port"] = self.port
        return out
