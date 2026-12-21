# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .global_stat_values import (
    AdminGlobalStatValuesResource,
    GlobalStatValuesResource,
)
from .stat_cycles import (
    AdminStatCyclesResource,
    StatCyclesResource,
)
from .stat_definitions import (
    AdminStatDefinitionsResource,
    StatDefinitionsResource,
)
from .user_stat_cycles import (
    AdminUserStatCyclesResource,
    UserStatCyclesResource,
)
from .user_stat_values import (
    AdminUserStatValuesResource,
    UserStatValuesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SocialAdmin:
    """Admin SOCIAL endpoints, reached through ``social.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def global_stat_values(self) -> AdminGlobalStatValuesResource:
        return AdminGlobalStatValuesResource(self._sdk)

    @cached_property
    def stat_cycles(self) -> AdminStatCyclesResource:
        return AdminStatCyclesResource(self._sdk)

    @cached_property
    def stat_definitions(self) -> AdminStatDefinitionsResource:
        return AdminStatDefinitionsResource(self._sdk)

    @cached_property
    def user_stat_cycles(self) -> AdminUserStatCyclesResource:
        return AdminUserStatCyclesResource(self._sdk)

    @cached_property
    def user_stat_values(self) -> AdminUserStatValuesResource:
        return AdminUserStatValuesResource(self._sdk)


class Social:
    """SOCIAL service. Create one with ``Social(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> SocialAdmin:
        return SocialAdmin(self._sdk)

    @cached_property
    def global_stat_values(self) -> GlobalStatValuesResource:
        return GlobalStatValuesResource(self._sdk)

    @cached_property
    def stat_cycles(self) -> StatCyclesResource:
        return StatCyclesResource(self._sdk)

    @cached_property
    def stat_definitions(self) -> StatDefinitionsResource:
        return StatDefinitionsResource(self._sdk)

    @cached_property
    def user_stat_cycles(self) -> UserStatCyclesResource:
        return UserStatCyclesResource(self._sdk)

    @cached_property
    def user_stat_values(self) -> UserStatValuesResource:
        return UserStatValuesResource(self._sdk)


__all__ = ["Social", "SocialAdmin"]
