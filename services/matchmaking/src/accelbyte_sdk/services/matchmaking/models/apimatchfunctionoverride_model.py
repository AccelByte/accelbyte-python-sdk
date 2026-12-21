# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIMatchFunctionOverride:
    """Per-phase match function overrides, allowing custom logic for specific matchmaking stages."""

    backfill_matches: str | None = None
    """Match function to use for the backfill matches phase."""
    enrichment: list[str] | None = None
    """Match functions to use for the enrichment phase."""
    make_matches: str | None = None
    """Match function to use for the make matches phase."""
    stat_codes: list[str] | None = None
    """Stat codes to fetch for enrichment during matchmaking."""
    validation: list[str] | None = None
    """Match functions to use for the validation phase."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchFunctionOverride":
        return cls(
            backfill_matches=d.get("backfill_matches"),
            enrichment=d.get("enrichment", []),
            make_matches=d.get("make_matches"),
            stat_codes=d.get("stat_codes", []),
            validation=d.get("validation", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_matches is not None:
            out["backfill_matches"] = self.backfill_matches
        if self.enrichment is not None:
            out["enrichment"] = self.enrichment
        if self.make_matches is not None:
            out["make_matches"] = self.make_matches
        if self.stat_codes is not None:
            out["stat_codes"] = self.stat_codes
        if self.validation is not None:
            out["validation"] = self.validation
        return out
