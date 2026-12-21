# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NosqlresourceNoSQLResourceConfiguration:
    """Capacity configuration for a NoSQL cluster, specifying minimum and maximum DCU limits and the scaling profile."""

    max_dcu: float
    """Maximum database capacity units (DCU) allowed for the cluster."""
    min_dcu: float
    """Minimum database capacity units (DCU) reserved for the cluster."""
    profile_name: str | None = None
    """Name of the capacity profile used to configure the cluster."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NosqlresourceNoSQLResourceConfiguration":
        return cls(
            max_dcu=d.get("maxDCU"),
            min_dcu=d.get("minDCU"),
            profile_name=d.get("profileName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_dcu is not None:
            out["maxDCU"] = self.max_dcu
        if self.min_dcu is not None:
            out["minDCU"] = self.min_dcu
        if self.profile_name is not None:
            out["profileName"] = self.profile_name
        return out
