# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apidshistoryevent_model import APIDSHistoryEvent
from .apipaginginfo_model import APIPagingInfo


@dataclass(kw_only=True)
class APIDSHistoryList:
    """Paged list of dedicated server history events."""

    events: list[APIDSHistoryEvent]
    """History events included in the current page of results."""
    paging: APIPagingInfo

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIDSHistoryList":
        return cls(
            events=[APIDSHistoryEvent.from_dict(x) for x in d.get("events") or []],
            paging=APIPagingInfo.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.events is not None:
            out["events"] = [x.to_dict() for x in self.events]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
