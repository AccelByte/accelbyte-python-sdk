# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelForgotPasswordResponse:
    """Response to a password reset request."""

    namespace: str
    """Namespace of the password reset request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelForgotPasswordResponse":
        return cls(
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
