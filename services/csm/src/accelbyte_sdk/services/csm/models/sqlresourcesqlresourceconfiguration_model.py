# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SqlresourceSQLResourceConfiguration:
    max_acu: float
    """Maximum Aurora Capacity Units (ACU) for the cluster."""
    min_acu: float
    """Minimum Aurora Capacity Units (ACU) for the cluster."""
    multi_az: bool
    """Whether the cluster is deployed across multiple availability zones."""
    profile_name: str | None = None
    """Name of the configuration profile applied to the cluster."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SqlresourceSQLResourceConfiguration":
        return cls(
            max_acu=d.get("maxACU"),
            min_acu=d.get("minACU"),
            multi_az=d.get("multiAZ"),
            profile_name=d.get("profileName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_acu is not None:
            out["maxACU"] = self.max_acu
        if self.min_acu is not None:
            out["minACU"] = self.min_acu
        if self.multi_az is not None:
            out["multiAZ"] = self.multi_az
        if self.profile_name is not None:
            out["profileName"] = self.profile_name
        return out
