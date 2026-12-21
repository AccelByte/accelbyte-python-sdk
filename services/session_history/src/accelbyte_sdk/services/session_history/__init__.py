# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .config import (
    AdminConfigResource,
)
from .game_sessions import (
    AdminGameSessionsResource,
    GameSessionsResource,
)
from .matchmaking_histories import (
    AdminMatchmakingHistoriesResource,
)
from .parties import (
    AdminPartiesResource,
)
from .tickets import (
    AdminTicketsResource,
)
from .xray_match_pools import (
    AdminXrayMatchPoolsResource,
)
from .xray_matches import (
    AdminXrayMatchesResource,
)
from .xray_metrics import (
    AdminXrayMetricsResource,
)
from .xray_tickets import (
    AdminXrayTicketsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SessionHistoryAdmin:
    """Admin SESSION HISTORY endpoints, reached through ``session_history.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def game_sessions(self) -> AdminGameSessionsResource:
        return AdminGameSessionsResource(self._sdk)

    @cached_property
    def matchmaking_histories(self) -> AdminMatchmakingHistoriesResource:
        return AdminMatchmakingHistoriesResource(self._sdk)

    @cached_property
    def parties(self) -> AdminPartiesResource:
        return AdminPartiesResource(self._sdk)

    @cached_property
    def tickets(self) -> AdminTicketsResource:
        return AdminTicketsResource(self._sdk)

    @cached_property
    def xray_match_pools(self) -> AdminXrayMatchPoolsResource:
        return AdminXrayMatchPoolsResource(self._sdk)

    @cached_property
    def xray_matches(self) -> AdminXrayMatchesResource:
        return AdminXrayMatchesResource(self._sdk)

    @cached_property
    def xray_metrics(self) -> AdminXrayMetricsResource:
        return AdminXrayMetricsResource(self._sdk)

    @cached_property
    def xray_tickets(self) -> AdminXrayTicketsResource:
        return AdminXrayTicketsResource(self._sdk)


class SessionHistory:
    """SESSION HISTORY service. Create one with ``SessionHistory(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> SessionHistoryAdmin:
        return SessionHistoryAdmin(self._sdk)

    @cached_property
    def game_sessions(self) -> GameSessionsResource:
        return GameSessionsResource(self._sdk)


__all__ = ["SessionHistory", "SessionHistoryAdmin"]
