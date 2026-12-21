# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimatchfunctionconfig_model import APIMatchFunctionConfig
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class APIListMatchFunctionsResponse:
    """Paginated list of match functions."""

    configs: list[APIMatchFunctionConfig] | None = None
    """List of match function configurations."""
    functions: list[str]
    """List of registered match function names."""
    pagination: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIListMatchFunctionsResponse":
        return cls(
            configs=[
                APIMatchFunctionConfig.from_dict(x) for x in d.get("configs") or []
            ],
            functions=d.get("functions", []),
            pagination=ModelsPagination.from_dict(d["pagination"])
            if d.get("pagination")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.configs is not None:
            out["configs"] = [x.to_dict() for x in self.configs]
        if self.functions is not None:
            out["functions"] = self.functions
        if self.pagination is not None:
            out["pagination"] = self.pagination.to_dict()
        return out
