# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsPlayerAttributesRequestBody,
    ApimodelsPlayerAttributesResponseBody,
    ApimodelsPlayersCurrentPlatformRequest,
    ApimodelsPlayersCurrentPlatformResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UsersResource:
    """Public users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_platforms(
        self,
        *,
        body: ApimodelsPlayersCurrentPlatformRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPlayersCurrentPlatformResponse]:
        """Retrieves the current platform for a list of players

        Get bulk players current platform.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/bulk/platform"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPlayersCurrentPlatformResponse.from_dict)

    async def list_my_attributes(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelsPlayerAttributesResponseBody]:
        """Retrieves the current user's player attributes

        Get player attributes.

        Field descriptions:
        - userID : user who owns the attributes.
        - crossplayEnabled : set to true if the player wants to enable crossplay to their session (default: false).
        - platforms : list of the player's 3rd party platform account information.
        - name : platform name. supported platforms: STEAM, XBOX, PSN
        - userID : platform userID
        - data : other data that the player wants to store.
        - PSN_PUSH_CONTEXT_ID: if provided, session will refer to this when performing session sync with PSN, otherwise will populate from session attributes
        - currentPlatform : latest user game platform.
        - roles : user role for matchmaking role base support.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/me/attributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPlayerAttributesResponseBody.from_dict)

    async def create_my_attributes(
        self,
        *,
        body: ApimodelsPlayerAttributesRequestBody | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPlayerAttributesResponseBody]:
        """Saves the current user's player attributes

        Behaves to upsert player's attributes.

        Field descriptions:
        - userID : user who owns the attributes.
        - crossplayEnabled : set to true if the player wants to enable crossplay to their session (default: false).
        - platforms : list of the player's 3rd party platform account information.
        - name : platform name. supported platforms: STEAM, XBOX, PSN
        - userID : platform userID
        - data : other data that the player wants to store.
        - PSN_PUSH_CONTEXT_ID: if provided, session will refer to this when performing session sync with PSN, otherwise will populate from session attributes
        - currentPlatform : latest user game platform.
        - roles : user role for matchmaking role base support.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/me/attributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPlayerAttributesResponseBody.from_dict)

    async def delete_attributes(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes the current user's player attributes

        Removes all player attributes for the current user, resetting them to defaults.

        Required permission: NAMESPACE:{namespace}:SESSION:PLAYER [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/me/attributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminUsersResource:
    """Admin users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_attributes(
        self,
        *,
        users: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ApimodelsPlayerAttributesResponseBody]]:
        """Retrieves player attributes for a list of users

        Admin get attributes of players.

        Field descriptions:
        - userID : user who owns the attributes.
        - crossplayEnabled : set to true if the player wants to enable crossplay to their session (default: false).
        - platforms : list of the player's 3rd party platform account information.
        - name : platform name. supported platforms: STEAM, XBOX, PSN
        - userID : platform userID
        - data : other data that the player wants to store.
        - PSN_PUSH_CONTEXT_ID: if provided, session will refer to this when performing session sync with PSN, otherwise will populate from session attributes, otherwise will populate from session attributes
        - currentPlatform : latest user game platform.
        - roles : user role for matchmaking role base support.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLAYER:{userId} [READ]

        Args:
            namespace: Game namespace
            users: Comma-separated userIDs
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/users/attributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if users is not None:
            builder = builder.with_query_param("users", users)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ApimodelsPlayerAttributesResponseBody.from_dict(x) for x in d],
        )

    async def list_attributes(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsPlayerAttributesResponseBody]:
        """Retrieves player attributes for a user

        Admin get attributes of a player.

        Field descriptions:
        - userID : user who owns the attributes.
        - crossplayEnabled : set to true if the player wants to enable crossplay to their session (default: false).
        - platforms : list of the player's 3rd party platform account information.
        - name : platform name. supported platforms: STEAM, XBOX, PSN
        - userID : platform userID
        - data : other data that the player wants to store.
        - PSN_PUSH_CONTEXT_ID: if provided, session will refer to this when performing session sync with PSN, otherwise will populate from session attributes
        - currentPlatform : latest user game platform.
        - roles : user role for matchmaking role base support.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLAYER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/users/{userId}/attributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPlayerAttributesResponseBody.from_dict)
