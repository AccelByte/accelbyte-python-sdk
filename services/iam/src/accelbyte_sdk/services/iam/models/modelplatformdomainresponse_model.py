# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonregistereddomain_model import AccountcommonRegisteredDomain


@dataclass(kw_only=True)
class ModelPlatformDomainResponse:
    """List of registered platform SSO domains."""

    registered_domains: list[AccountcommonRegisteredDomain]
    """Registered SSO domain entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformDomainResponse":
        return cls(
            registered_domains=[
                AccountcommonRegisteredDomain.from_dict(x)
                for x in d.get("registeredDomains") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.registered_domains is not None:
            out["registeredDomains"] = [x.to_dict() for x in self.registered_domains]
        return out
