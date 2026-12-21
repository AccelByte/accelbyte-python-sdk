# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .backfill import (
    AdminBackfillResource,
    BackfillResource,
)
from .config import (
    AdminConfigResource,
    ConfigResource,
)
from .feature_flags import (
    AdminFeatureFlagsResource,
)
from .match_functions import (
    AdminMatchFunctionsResource,
)
from .match_pools import (
    AdminMatchPoolsResource,
    MatchPoolsResource,
)
from .match_tickets import (
    MatchTicketsResource,
)
from .rule_sets import (
    AdminRuleSetsResource,
)
from .xray_config import (
    AdminXrayConfigResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class MatchmakingAdmin:
    """Admin MATCHMAKING endpoints, reached through ``matchmaking.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def backfill(self) -> AdminBackfillResource:
        return AdminBackfillResource(self._sdk)

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def feature_flags(self) -> AdminFeatureFlagsResource:
        return AdminFeatureFlagsResource(self._sdk)

    @cached_property
    def match_functions(self) -> AdminMatchFunctionsResource:
        return AdminMatchFunctionsResource(self._sdk)

    @cached_property
    def match_pools(self) -> AdminMatchPoolsResource:
        return AdminMatchPoolsResource(self._sdk)

    @cached_property
    def rule_sets(self) -> AdminRuleSetsResource:
        return AdminRuleSetsResource(self._sdk)

    @cached_property
    def xray_config(self) -> AdminXrayConfigResource:
        return AdminXrayConfigResource(self._sdk)


class Matchmaking:
    """MATCHMAKING service. Create one with ``Matchmaking(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> MatchmakingAdmin:
        return MatchmakingAdmin(self._sdk)

    @cached_property
    def backfill(self) -> BackfillResource:
        return BackfillResource(self._sdk)

    @cached_property
    def config(self) -> ConfigResource:
        return ConfigResource(self._sdk)

    @cached_property
    def match_pools(self) -> MatchPoolsResource:
        return MatchPoolsResource(self._sdk)

    @cached_property
    def match_tickets(self) -> MatchTicketsResource:
        return MatchTicketsResource(self._sdk)


__all__ = ["Matchmaking", "MatchmakingAdmin"]
