# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainAllowedInterceptedPort:
    port: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainAllowedInterceptedPort":
        return cls(
            port=d.get("port"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.port is not None:
            out["port"] = self.port
        return out
