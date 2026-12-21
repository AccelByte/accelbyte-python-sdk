# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .events import (
    AdminEventsResource,
    EventsResource,
)
from .namespaces import (
    AdminNamespacesResource,
)
from .steam_playtime import (
    SteamPlaytimeResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GameTelemetryAdmin:
    """Admin GAME TELEMETRY endpoints, reached through ``game_telemetry.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def events(self) -> AdminEventsResource:
        return AdminEventsResource(self._sdk)

    @cached_property
    def namespaces(self) -> AdminNamespacesResource:
        return AdminNamespacesResource(self._sdk)


class GameTelemetry:
    """GAME TELEMETRY service. Create one with ``GameTelemetry(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> GameTelemetryAdmin:
        return GameTelemetryAdmin(self._sdk)

    @cached_property
    def events(self) -> EventsResource:
        return EventsResource(self._sdk)

    @cached_property
    def steam_playtime(self) -> SteamPlaytimeResource:
        return SteamPlaytimeResource(self._sdk)


__all__ = ["GameTelemetry", "GameTelemetryAdmin"]
