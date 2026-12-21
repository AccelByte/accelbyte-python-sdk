# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dtoplatformaccountclosureclientresponse_model import (
    DTOPlatformAccountClosureClientResponse,
)


@dataclass(kw_only=True)
class DTOPlatformAccountClosureClientsResponse:
    """List of platform account closure client configurations."""

    data: list[DTOPlatformAccountClosureClientResponse]
    """Array of platform account closure client configurations."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOPlatformAccountClosureClientsResponse":
        return cls(
            data=[
                DTOPlatformAccountClosureClientResponse.from_dict(x)
                for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
