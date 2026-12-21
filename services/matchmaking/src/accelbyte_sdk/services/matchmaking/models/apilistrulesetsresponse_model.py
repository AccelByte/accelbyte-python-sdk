# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimatchrulesetnamedata_model import APIMatchRuleSetNameData
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class APIListRuleSetsResponse:
    """Paginated list of rule sets."""

    data: list[APIMatchRuleSetNameData] | None = None
    """List of rule set name records."""
    pagination: ModelsPagination | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIListRuleSetsResponse":
        return cls(
            data=[APIMatchRuleSetNameData.from_dict(x) for x in d.get("data") or []],
            pagination=ModelsPagination.from_dict(d["pagination"])
            if d.get("pagination")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.pagination is not None:
            out["pagination"] = self.pagination.to_dict()
        return out
