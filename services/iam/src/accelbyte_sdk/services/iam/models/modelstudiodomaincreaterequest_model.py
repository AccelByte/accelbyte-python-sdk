# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelStudioDomainCreateRequest:
    domain: str
    """Domain to claim, e.g. example.com. An internationalized domain is accepted in Unicode or punycode form."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelStudioDomainCreateRequest":
        return cls(
            domain=d.get("domain"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.domain is not None:
            out["domain"] = self.domain
        return out
