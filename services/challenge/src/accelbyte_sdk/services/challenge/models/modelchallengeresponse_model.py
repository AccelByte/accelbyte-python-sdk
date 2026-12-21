# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrecoveryconfig_model import ModelRecoveryConfig
from .modelresetconfig_model import ModelResetConfig
from .modelchallengeslotresponse_model import ModelChallengeSlotResponse


@dataclass(kw_only=True)
class ModelChallengeResponse:
    """Challenge configuration and metadata returned from challenge operations."""

    active_goals_per_rotation: int
    """Number of goals active per rotation period. Used when the challenge uses the RANDOMIZED assignment rule."""
    assignment_rule: str
    """Rule controlling goal distribution among users. Valid values: FIXED, RANDOMIZED, UNSCHEDULED, CUSTOM."""
    auto_claim: bool
    """Whether the rewards of a completed goal are granted without a claim call."""
    auto_claim_enabled_at: str | None = None
    """When autoClaim was last turned on. Format: ISO 8601 (RFC 3339). Absent when never on."""
    code: str
    """Unique code identifying the challenge. Uses only lowercase letters, numbers, and hyphens, starting and ending with a letter."""
    created_at: str
    """Challenge creation timestamp. Format: ISO 8601 (RFC 3339)."""
    description: str
    """Optional text description of the challenge."""
    end_after: int | None = None
    """Number of rotation periods after which the challenge retires. Omit to use endDate or create a challenge that never ends."""
    end_date: str | None = None
    """Timestamp when the challenge ends. Format: ISO 8601 (RFC 3339)."""
    goals_visibility: str
    """Controls which goals are visible to users. SHOWALL shows all goals; PERIODONLY shows only active goals in the current rotation."""
    hold_window: str | None = None
    """How long a recoverable streak break is held. Valid values: endOfDay, endOfCycle. Present only for the streak model."""
    model: str
    """How progress through the cycles is counted. Valid values: fixedCalendar, cumulative, streak."""
    name: str
    """Display name of the challenge."""
    on_track_end: str
    """What happens after the last step of a track. Valid values: stop, restart."""
    randomized_per_rotation: bool
    """Whether goals randomize to a new period each rotation. When false, each goal stays in the same period."""
    recovery: ModelRecoveryConfig | None = None
    """Missed-cycle recovery config in force. Absent when the challenge has none."""
    repeat_after: int | None = None
    """Number of periods after which the challenge goals repeat."""
    reset_config: ModelResetConfig
    rotation: str
    """Duration of each goal rotation period. Valid values: DAILY, WEEKLY, MONTHLY, NONE."""
    start_date: str
    """Timestamp when the challenge starts. Format: ISO 8601 (RFC 3339)."""
    start_mode: str
    """How a player's days are counted. Valid values: calendar, player."""
    status: str
    """Current status of the challenge. Valid values: INIT, TIED, RETIRED."""
    tags: list[str] | None = None
    """Labels attached to the challenge for filtering and categorisation."""
    template_slots: list[ModelChallengeSlotResponse] | None = None
    updated_at: str
    """Timestamp when the challenge was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelChallengeResponse":
        return cls(
            active_goals_per_rotation=d.get("activeGoalsPerRotation"),
            assignment_rule=d.get("assignmentRule"),
            auto_claim=d.get("autoClaim"),
            auto_claim_enabled_at=d.get("autoClaimEnabledAt"),
            code=d.get("code"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            end_after=d.get("endAfter"),
            end_date=d.get("endDate"),
            goals_visibility=d.get("goalsVisibility"),
            hold_window=d.get("holdWindow"),
            model=d.get("model"),
            name=d.get("name"),
            on_track_end=d.get("onTrackEnd"),
            randomized_per_rotation=d.get("randomizedPerRotation"),
            recovery=ModelRecoveryConfig.from_dict(d["recovery"])
            if d.get("recovery")
            else None,
            repeat_after=d.get("repeatAfter"),
            reset_config=ModelResetConfig.from_dict(d["resetConfig"])
            if d.get("resetConfig")
            else None,
            rotation=d.get("rotation"),
            start_date=d.get("startDate"),
            start_mode=d.get("startMode"),
            status=d.get("status"),
            tags=d.get("tags", []),
            template_slots=[
                ModelChallengeSlotResponse.from_dict(x)
                for x in d.get("templateSlots") or []
            ],
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active_goals_per_rotation is not None:
            out["activeGoalsPerRotation"] = self.active_goals_per_rotation
        if self.assignment_rule is not None:
            out["assignmentRule"] = self.assignment_rule
        if self.auto_claim is not None:
            out["autoClaim"] = self.auto_claim
        if self.auto_claim_enabled_at is not None:
            out["autoClaimEnabledAt"] = self.auto_claim_enabled_at
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.end_after is not None:
            out["endAfter"] = self.end_after
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.goals_visibility is not None:
            out["goalsVisibility"] = self.goals_visibility
        if self.hold_window is not None:
            out["holdWindow"] = self.hold_window
        if self.model is not None:
            out["model"] = self.model
        if self.name is not None:
            out["name"] = self.name
        if self.on_track_end is not None:
            out["onTrackEnd"] = self.on_track_end
        if self.randomized_per_rotation is not None:
            out["randomizedPerRotation"] = self.randomized_per_rotation
        if self.recovery is not None:
            out["recovery"] = self.recovery.to_dict()
        if self.repeat_after is not None:
            out["repeatAfter"] = self.repeat_after
        if self.reset_config is not None:
            out["resetConfig"] = self.reset_config.to_dict()
        if self.rotation is not None:
            out["rotation"] = self.rotation
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.start_mode is not None:
            out["startMode"] = self.start_mode
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        if self.template_slots is not None:
            out["templateSlots"] = [x.to_dict() for x in self.template_slots]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
