# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOXboxBPCertValidationRequest:
    """Request body for validating an Xbox Business Partner certificate."""

    bp_cert: str
    """Xbox Business Partner certificate file contents."""
    password: str
    """Password to decrypt the Xbox Business Partner certificate."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOXboxBPCertValidationRequest":
        return cls(
            bp_cert=d.get("bpCert"),
            password=d.get("password"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bp_cert is not None:
            out["bpCert"] = self.bp_cert
        if self.password is not None:
            out["password"] = self.password
        return out
