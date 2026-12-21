# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    HandlersGetUsersPresenceResponse,
    ModelRequestUserPresence,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PresenceResource:
    """Public presence endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_ids: str,
        count_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[HandlersGetUsersPresenceResponse]:
        """Queries presence status for a list of users

        Query users presence with given namespace and userIds.

        Args:
            namespace: Game namespace
            count_only: Return only number of players for each availability status
            user_ids: Comma separated value of userIds
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/public/presence/namespaces/{namespace}/users/presence"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if count_only is not None:
            builder = builder.with_query_param("countOnly", count_only)
        builder = builder.with_query_param("userIds", user_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, HandlersGetUsersPresenceResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelRequestUserPresence | dict[str, Any],
        count_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[HandlersGetUsersPresenceResponse]:
        """Queries presence status for a list of users

        Query users presence with given namespace and userIds.

        Args:
            namespace: Game namespace
            count_only: Return only number of players for each availability status
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/public/presence/namespaces/{namespace}/users/presence"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if count_only is not None:
            builder = builder.with_query_param("countOnly", count_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, HandlersGetUsersPresenceResponse.from_dict)
