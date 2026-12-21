# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .achievements import (
    AdminAchievementsResource,
    AchievementsResource,
)
from .collaborative_progress import (
    AdminCollaborativeProgressResource,
    CollaborativeProgressResource,
)
from .platform_achievements import (
    AdminPlatformAchievementsResource,
)
from .tags import (
    AdminTagsResource,
    TagsResource,
)
from .user_progress import (
    AdminUserProgressResource,
    UserProgressResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AchievementAdmin:
    """Admin ACHIEVEMENT endpoints, reached through ``achievement.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def achievements(self) -> AdminAchievementsResource:
        return AdminAchievementsResource(self._sdk)

    @cached_property
    def collaborative_progress(self) -> AdminCollaborativeProgressResource:
        return AdminCollaborativeProgressResource(self._sdk)

    @cached_property
    def platform_achievements(self) -> AdminPlatformAchievementsResource:
        return AdminPlatformAchievementsResource(self._sdk)

    @cached_property
    def tags(self) -> AdminTagsResource:
        return AdminTagsResource(self._sdk)

    @cached_property
    def user_progress(self) -> AdminUserProgressResource:
        return AdminUserProgressResource(self._sdk)


class Achievement:
    """ACHIEVEMENT service. Create one with ``Achievement(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> AchievementAdmin:
        return AchievementAdmin(self._sdk)

    @cached_property
    def achievements(self) -> AchievementsResource:
        return AchievementsResource(self._sdk)

    @cached_property
    def collaborative_progress(self) -> CollaborativeProgressResource:
        return CollaborativeProgressResource(self._sdk)

    @cached_property
    def tags(self) -> TagsResource:
        return TagsResource(self._sdk)

    @cached_property
    def user_progress(self) -> UserProgressResource:
        return UserProgressResource(self._sdk)


__all__ = ["Achievement", "AchievementAdmin"]
