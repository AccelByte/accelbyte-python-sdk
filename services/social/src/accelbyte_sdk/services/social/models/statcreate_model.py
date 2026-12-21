# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .cycleoverriderequest_model import CycleOverrideRequest


@dataclass(kw_only=True)
class StatCreate:
    """Request body for creating a new stat definition."""

    cap_cycle_override: bool | None = None
    """Whether reaching a stat cycle's min/max cap blocks further updates. When true, all updates halt if any cycle hits its cap. Defaults to false."""
    cycle_ids: list[str] | None = None
    """List of stat cycle IDs this stat participates in."""
    cycle_overrides: list[CycleOverrideRequest] | None = None
    """Per-cycle overrides for the stat's value bounds."""
    default_value: float
    """Initial value assigned to a user's stat item when first created."""
    description: str | None = None
    """Human-readable description of the stat."""
    global_aggregation_method: str | None = None
    """The aggregation method for global stat, default TOTAL"""
    ignore_additional_data_on_value_rejected: bool | None = None
    """Whether to discard the extra data when the server rejects a stat update due to the value being out of bounds."""
    increment_only: bool | None = None
    """Whether the stat value can only increase, never decrease."""
    is_public: bool | None = None
    """Whether this stat is visible to other users."""
    maximum: float | None = None
    """Default value is 1.7976931348623157e+308"""
    minimum: float | None = None
    """Default value is 0.0"""
    name: str
    """Human-readable display name of the stat."""
    set_as_global: bool | None = None
    """Whether to maintain an aggregated global stat item across all users."""
    set_by: str
    """Who can update this stat. Valid values: `CLIENT`, `SERVER`."""
    stat_code: str
    """Unique code identifying this stat definition."""
    tags: list[str] | None = None
    """Tags associated with this stat for filtering or categorization."""
    visibility: str | None = None
    """The visibility for a stat, the default SHOWALL"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatCreate":
        return cls(
            cap_cycle_override=d.get("capCycleOverride"),
            cycle_ids=d.get("cycleIds", []),
            cycle_overrides=[
                CycleOverrideRequest.from_dict(x) for x in d.get("cycleOverrides") or []
            ],
            default_value=d.get("defaultValue"),
            description=d.get("description"),
            global_aggregation_method=d.get("globalAggregationMethod"),
            ignore_additional_data_on_value_rejected=d.get(
                "ignoreAdditionalDataOnValueRejected"
            ),
            increment_only=d.get("incrementOnly"),
            is_public=d.get("isPublic"),
            maximum=d.get("maximum"),
            minimum=d.get("minimum"),
            name=d.get("name"),
            set_as_global=d.get("setAsGlobal"),
            set_by=d.get("setBy"),
            stat_code=d.get("statCode"),
            tags=d.get("tags", []),
            visibility=d.get("visibility"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cap_cycle_override is not None:
            out["capCycleOverride"] = self.cap_cycle_override
        if self.cycle_ids is not None:
            out["cycleIds"] = self.cycle_ids
        if self.cycle_overrides is not None:
            out["cycleOverrides"] = [x.to_dict() for x in self.cycle_overrides]
        if self.default_value is not None:
            out["defaultValue"] = self.default_value
        if self.description is not None:
            out["description"] = self.description
        if self.global_aggregation_method is not None:
            out["globalAggregationMethod"] = self.global_aggregation_method
        if self.ignore_additional_data_on_value_rejected is not None:
            out[
                "ignoreAdditionalDataOnValueRejected"
            ] = self.ignore_additional_data_on_value_rejected
        if self.increment_only is not None:
            out["incrementOnly"] = self.increment_only
        if self.is_public is not None:
            out["isPublic"] = self.is_public
        if self.maximum is not None:
            out["maximum"] = self.maximum
        if self.minimum is not None:
            out["minimum"] = self.minimum
        if self.name is not None:
            out["name"] = self.name
        if self.set_as_global is not None:
            out["setAsGlobal"] = self.set_as_global
        if self.set_by is not None:
            out["setBy"] = self.set_by
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.tags is not None:
            out["tags"] = self.tags
        if self.visibility is not None:
            out["visibility"] = self.visibility
        return out
