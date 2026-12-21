# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgetinboxmessagesresponsedata_model import ModelsGetInboxMessagesResponseData


@dataclass(kw_only=True)
class ModelsGetInboxMessagesResponse:
    """Paginated list of inbox messages."""

    data: list[ModelsGetInboxMessagesResponseData]
    """List of inbox messages."""
    next_: str
    """Cursor for forward pagination."""
    previous: str
    """Cursor for backward pagination."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetInboxMessagesResponse":
        return cls(
            data=[
                ModelsGetInboxMessagesResponseData.from_dict(x)
                for x in d.get("data") or []
            ],
            next_=d.get("next"),
            previous=d.get("previous"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.next_ is not None:
            out["next"] = self.next_
        if self.previous is not None:
            out["previous"] = self.previous
        return out
