# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelTargetTokenCodeResponse:
    """Short-lived authorization code for obtaining a target namespace token."""

    code: str
    """Authorization code for exchanging a target namespace token."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelTargetTokenCodeResponse":
        return cls(
            code=d.get("code"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        return out
