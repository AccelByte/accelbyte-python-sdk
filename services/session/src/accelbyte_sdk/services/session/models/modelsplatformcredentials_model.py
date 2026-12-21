# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspsnappservercredentials_model import ModelsPSNAppServerCredentials
from .modelsxblcertificatecredential_model import ModelsXBLCertificateCredential


@dataclass(kw_only=True)
class ModelsPlatformCredentials:
    """Platform credentials for native session synchronization."""

    psn: ModelsPSNAppServerCredentials
    updated_at: str
    """Timestamp when the platform credentials were last updated. Format: ISO 8601 (RFC 3339)."""
    xbox: ModelsXBLCertificateCredential | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPlatformCredentials":
        return cls(
            psn=ModelsPSNAppServerCredentials.from_dict(d["psn"])
            if d.get("psn")
            else None,
            updated_at=d.get("updatedAt"),
            xbox=ModelsXBLCertificateCredential.from_dict(d["xbox"])
            if d.get("xbox")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.psn is not None:
            out["psn"] = self.psn.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.xbox is not None:
            out["xbox"] = self.xbox.to_dict()
        return out
