# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClientmodelV3ClientUpdateSecretRequest:
    """Request to update an OAuth client secret."""

    new_secret: str
    """New secret to replace the current client secret."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelV3ClientUpdateSecretRequest":
        return cls(
            new_secret=d.get("newSecret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.new_secret is not None:
            out["newSecret"] = self.new_secret
        return out
