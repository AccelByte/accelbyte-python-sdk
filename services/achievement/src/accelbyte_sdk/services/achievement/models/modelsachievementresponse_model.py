# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsicon_model import ModelsIcon


@dataclass(kw_only=True)
class ModelsAchievementResponse:
    """Achievement details, including localized text, progression settings, and icon metadata."""

    achievement_code: str
    """Unique code for the achievement."""
    created_at: str
    """Timestamp marking achievement creation. Format: ISO 8601 (RFC 3339)."""
    custom_attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the achievement."""
    default_language: str
    """Default language used for localized achievement text."""
    description: dict[str, str]
    """Localized achievement descriptions keyed by language code."""
    global_: bool
    """Whether the achievement applies globally across users."""
    goal_value: float | None = None
    """Progress value required to unlock the achievement."""
    hidden: bool
    """Whether the achievement stays hidden until someone reveals it."""
    incremental: bool
    """Whether the service tracks progress toward the achievement incrementally."""
    list_order: int
    """Display order of the achievement in achievement lists."""
    locked_icons: list[ModelsIcon]
    """Icons shown while the achievement is still locked."""
    name: dict[str, str]
    """Localized achievement names keyed by language code."""
    namespace: str
    """Namespace the achievement belongs to."""
    stat_code: str | None = None
    """Statistic code used to track incremental progress."""
    status: str | None = None
    """Achievement progression status."""
    tags: list[str]
    """Tags associated with the achievement."""
    unlocked_icons: list[ModelsIcon]
    """Icons shown after someone unlocks the achievement."""
    updated_at: str
    """Timestamp when the achievement was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAchievementResponse":
        return cls(
            achievement_code=d.get("achievementCode"),
            created_at=d.get("createdAt"),
            custom_attributes=d.get("customAttributes"),
            default_language=d.get("defaultLanguage"),
            description=d.get("description"),
            global_=d.get("global"),
            goal_value=d.get("goalValue"),
            hidden=d.get("hidden"),
            incremental=d.get("incremental"),
            list_order=d.get("listOrder"),
            locked_icons=[ModelsIcon.from_dict(x) for x in d.get("lockedIcons") or []],
            name=d.get("name"),
            namespace=d.get("namespace"),
            stat_code=d.get("statCode"),
            status=d.get("status"),
            tags=d.get("tags", []),
            unlocked_icons=[
                ModelsIcon.from_dict(x) for x in d.get("unlockedIcons") or []
            ],
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.default_language is not None:
            out["defaultLanguage"] = self.default_language
        if self.description is not None:
            out["description"] = self.description
        if self.global_ is not None:
            out["global"] = self.global_
        if self.goal_value is not None:
            out["goalValue"] = self.goal_value
        if self.hidden is not None:
            out["hidden"] = self.hidden
        if self.incremental is not None:
            out["incremental"] = self.incremental
        if self.list_order is not None:
            out["listOrder"] = self.list_order
        if self.locked_icons is not None:
            out["lockedIcons"] = [x.to_dict() for x in self.locked_icons]
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        if self.unlocked_icons is not None:
            out["unlockedIcons"] = [x.to_dict() for x in self.unlocked_icons]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
