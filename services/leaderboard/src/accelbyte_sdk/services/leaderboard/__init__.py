# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .global_rankings import (
    AdminGlobalRankingsResource,
    GlobalRankingsResource,
)
from .leaderboards import (
    AdminLeaderboardsResource,
    LeaderboardsResource,
)
from .user_rankings import (
    AdminUserRankingsResource,
    UserRankingsResource,
)
from .visibility import (
    AdminVisibilityResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LeaderboardAdmin:
    """Admin LEADERBOARD endpoints, reached through ``leaderboard.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def global_rankings(self) -> AdminGlobalRankingsResource:
        return AdminGlobalRankingsResource(self._sdk)

    @cached_property
    def leaderboards(self) -> AdminLeaderboardsResource:
        return AdminLeaderboardsResource(self._sdk)

    @cached_property
    def user_rankings(self) -> AdminUserRankingsResource:
        return AdminUserRankingsResource(self._sdk)

    @cached_property
    def visibility(self) -> AdminVisibilityResource:
        return AdminVisibilityResource(self._sdk)


class Leaderboard:
    """LEADERBOARD service. Create one with ``Leaderboard(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> LeaderboardAdmin:
        return LeaderboardAdmin(self._sdk)

    @cached_property
    def global_rankings(self) -> GlobalRankingsResource:
        return GlobalRankingsResource(self._sdk)

    @cached_property
    def leaderboards(self) -> LeaderboardsResource:
        return LeaderboardsResource(self._sdk)

    @cached_property
    def user_rankings(self) -> UserRankingsResource:
        return UserRankingsResource(self._sdk)


__all__ = ["Leaderboard", "LeaderboardAdmin"]
