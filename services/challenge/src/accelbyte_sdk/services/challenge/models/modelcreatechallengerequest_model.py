# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrecoveryconfig_model import ModelRecoveryConfig
from .modelresetconfig_model import ModelResetConfig


@dataclass(kw_only=True)
class ModelCreateChallengeRequest:
    """Configuration for creating a new challenge."""

    active_goals_per_rotation: int | None = None
    """Number of goals to activate per rotation. Used when the challenge uses the RANDOMIZED assignment rule."""
    assignment_rule: str
    """Rule controlling goal distribution among users. Valid values: FIXED, RANDOMIZED, UNSCHEDULED, CUSTOM."""
    auto_claim: bool
    """Grant the rewards of a completed goal without a claim call. Default false."""
    code: str
    """Challenge code using only lowercase letters, numbers, and hyphens, starting and ending with a letter."""
    description: str | None = None
    """Optional text description of the challenge."""
    end_after: int | None = None
    """Number of rotation periods after which the challenge retires. Omit to use endDate or create a challenge that never ends."""
    end_date: str | None = None
    """Timestamp when the challenge ends. Format: ISO 8601 (RFC 3339)."""
    goals_visibility: str
    """Controls which goals are visible to users. SHOWALL shows all goals; PERIODONLY shows only active goals in the current rotation."""
    hold_window: str | None = None
    """How long a recoverable streak break is held before it becomes a new run (streak with recovery only): endOfDay (default, the end of the UTC day of the return activity) or endOfCycle (the end of the return cycle). Cannot change once the challenge is live."""
    model: str | None = None
    """How progress through the cycles is counted. fixedCalendar (default); cumulative (the Nth reward for the Nth active cycle) or streak (one step per cycle in a row; a missed cycle starts a new run). cumulative and streak always start on the player's first cycle. Cannot change once the challenge is live."""
    name: str
    """Display name of the challenge."""
    on_track_end: str | None = None
    """What happens after the last step of a cumulative or streak track. stop (default) or restart. Cannot change once the challenge is live."""
    randomized_per_rotation: bool | None = None
    """Whether goals randomize to a new period each rotation. When false, each goal stays in the same period."""
    recovery: ModelRecoveryConfig | None = None
    """Missed-cycle recovery config (startMode player only). A change of a live challenge applies from the next reset."""
    repeat_after: int | None = None
    """Number of periods after which the challenge goals repeat."""
    reset_config: ModelResetConfig | None = None
    rotation: str
    """Duration of each goal rotation period. Valid values: DAILY, WEEKLY, MONTHLY, NONE."""
    start_date: str
    """Timestamp when the challenge starts. Format: ISO 8601 (RFC 3339)."""
    start_mode: str | None = None
    """How a player's days are counted. calendar (default): every player follows the challenge calendar. player: each player's Day 1 is their own first day (DAILY, FIXED assignment with repeatAfter only; cannot change once the challenge is live)."""
    tags: list[str] | None = None
    """Labels attached to the challenge for filtering and categorisation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCreateChallengeRequest":
        return cls(
            active_goals_per_rotation=d.get("activeGoalsPerRotation"),
            assignment_rule=d.get("assignmentRule"),
            auto_claim=d.get("autoClaim"),
            code=d.get("code"),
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
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active_goals_per_rotation is not None:
            out["activeGoalsPerRotation"] = self.active_goals_per_rotation
        if self.assignment_rule is not None:
            out["assignmentRule"] = self.assignment_rule
        if self.auto_claim is not None:
            out["autoClaim"] = self.auto_claim
        if self.code is not None:
            out["code"] = self.code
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
        if self.tags is not None:
            out["tags"] = self.tags
        return out
