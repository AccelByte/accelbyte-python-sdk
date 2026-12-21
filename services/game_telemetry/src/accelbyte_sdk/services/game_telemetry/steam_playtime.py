# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PlayTimeResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SteamPlaytimeResource:
    """Public steam-playtime endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        steam_id: str,
    ) -> Result[PlayTimeResponse]:
        """Retrieves a player's total Steam playtime for a specific game

        Retrieves the player's total Steam playtime for a specific game (AppId) and caches the result. The player's Steam account must be public for the service to access their playtime data.

        Args:
            steam_id: Steam account ID of the player.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/game-telemetry/v1/protected/steamIds/{steamId}/playtime"
            )
            .with_bearer_token()
            .with_path_param("steamId", steam_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlayTimeResponse.from_dict)

    async def update(
        self,
        *,
        playtime: str,
        steam_id: str,
    ) -> Result[PlayTimeResponse]:
        """Updates a player's cached Steam playtime for a specific game

        Updates the player's total Steam playtime in the cache for a specific game (AppId).

        Args:
            playtime: Total playtime value to set, in minutes.
            steam_id: Steam account ID of the player.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/game-telemetry/v1/protected/steamIds/{steamId}/playtime/{playtime}"
            )
            .with_bearer_token()
            .with_path_param("playtime", playtime)
            .with_path_param("steamId", steam_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PlayTimeResponse.from_dict)
