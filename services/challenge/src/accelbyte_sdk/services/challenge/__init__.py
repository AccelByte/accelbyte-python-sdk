# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .assignment_plugins import (
    AdminAssignmentPluginsResource,
)
from .challenges import (
    AdminChallengesResource,
    ChallengesResource,
)
from .goals import (
    AdminGoalsResource,
    GoalsResource,
)
from .progress import (
    AdminProgressResource,
    ProgressResource,
)
from .retention import (
    AdminRetentionResource,
)
from .schedules import (
    AdminSchedulesResource,
    SchedulesResource,
)
from .utilities import (
    AdminUtilitiesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ChallengeAdmin:
    """Admin CHALLENGE endpoints, reached through ``challenge.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def assignment_plugins(self) -> AdminAssignmentPluginsResource:
        return AdminAssignmentPluginsResource(self._sdk)

    @cached_property
    def challenges(self) -> AdminChallengesResource:
        return AdminChallengesResource(self._sdk)

    @cached_property
    def goals(self) -> AdminGoalsResource:
        return AdminGoalsResource(self._sdk)

    @cached_property
    def progress(self) -> AdminProgressResource:
        return AdminProgressResource(self._sdk)

    @cached_property
    def retention(self) -> AdminRetentionResource:
        return AdminRetentionResource(self._sdk)

    @cached_property
    def schedules(self) -> AdminSchedulesResource:
        return AdminSchedulesResource(self._sdk)

    @cached_property
    def utilities(self) -> AdminUtilitiesResource:
        return AdminUtilitiesResource(self._sdk)


class Challenge:
    """CHALLENGE service. Create one with ``Challenge(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> ChallengeAdmin:
        return ChallengeAdmin(self._sdk)

    @cached_property
    def challenges(self) -> ChallengesResource:
        return ChallengesResource(self._sdk)

    @cached_property
    def goals(self) -> GoalsResource:
        return GoalsResource(self._sdk)

    @cached_property
    def progress(self) -> ProgressResource:
        return ProgressResource(self._sdk)

    @cached_property
    def schedules(self) -> SchedulesResource:
        return SchedulesResource(self._sdk)


__all__ = ["Challenge", "ChallengeAdmin"]
