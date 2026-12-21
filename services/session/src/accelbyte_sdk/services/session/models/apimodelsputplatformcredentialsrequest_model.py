# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelspsnappservercredentialrecord_model import (
    ApimodelsPSNAppServerCredentialRecord,
)


@dataclass(kw_only=True)
class ApimodelsPutPlatformCredentialsRequest:
    """Request to update platform credentials for native session synchronization."""

    psn: ApimodelsPSNAppServerCredentialRecord

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPutPlatformCredentialsRequest":
        return cls(
            psn=ApimodelsPSNAppServerCredentialRecord.from_dict(d["psn"])
            if d.get("psn")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.psn is not None:
            out["psn"] = self.psn.to_dict()
        return out
