# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsSessionStorageRequest:
    """Request to update session storage data."""

    leader: dict[str, Any]
    """Storage data associated with the session leader, as a JSON object."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsSessionStorageRequest":
        return cls(
            leader=d.get("leader"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leader is not None:
            out["leader"] = self.leader
        return out
