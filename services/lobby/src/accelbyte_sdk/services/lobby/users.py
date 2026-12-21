# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsBlockPlayerRequest,
    ModelsGetAllPlayerBlockedByUsersResponse,
    ModelsGetAllPlayerBlockedUsersResponse,
    ModelsGetBulkAllPlayerBlockedUsersRequest,
    ModelsGetBulkAllPlayerBlockedUsersResponse,
    ModelsGetLobbyCcuResponse,
    ModelsListBlockedPlayerRequest,
    ModelsListUnblockPlayerRequest,
    ModelsUnblockPlayerRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UsersResource:
    """Public users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def block(
        self,
        *,
        body: ModelsBlockPlayerRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Blocks a player by user ID

        Required valid user authorization
        add blocked players in a namespace based on user id

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/public/player/namespaces/{namespace}/users/me/block"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_blocked(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllPlayerBlockedUsersResponse]:
        """Lists players blocked by the current user

        Lists players blocked by the current user in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/public/player/namespaces/{namespace}/users/me/blocked"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllPlayerBlockedUsersResponse.from_dict)

    async def list_blocked_by(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllPlayerBlockedByUsersResponse]:
        """Lists players who have blocked the current user

        Lists players who have blocked the current user in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/public/player/namespaces/{namespace}/users/me/blocked-by"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllPlayerBlockedByUsersResponse.from_dict)

    async def unblock(
        self,
        *,
        body: ModelsUnblockPlayerRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes the block on a player by user ID

        Required valid user authorization
        unblock player in a namespace based on user id

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/public/player/namespaces/{namespace}/users/me/unblock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminUsersResource:
    """Admin users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_ccu(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsGetLobbyCcuResponse]:
        """Retrieves the number of players currently connected to the lobby

        Get the number of players connected to the Lobby in the given namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:LOBBY:CCU [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/ccu"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLobbyCcuResponse.from_dict)

    async def bulk_get_blocked(
        self,
        *,
        body: ModelsGetBulkAllPlayerBlockedUsersRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetBulkAllPlayerBlockedUsersResponse]:
        """Retrieves blocked players for a list of users

        Get blocked players data by bulk user ids in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PLAYER:BLOCK [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/users/bulk/blocked"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetBulkAllPlayerBlockedUsersResponse.from_dict)

    async def list_blocked(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllPlayerBlockedUsersResponse]:
        """Retrieves blocked players for a specified user

        Get blocked players data by user id in a namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PLAYER:BLOCK [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/users/{userId}/blocked"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllPlayerBlockedUsersResponse.from_dict)

    async def list_blocked_by(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllPlayerBlockedByUsersResponse]:
        """Retrieves players who have blocked a specified user

        Load get players who blocked this player in a namespace based on user id

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PLAYER:BLOCK [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/users/{userId}/blocked-by"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllPlayerBlockedByUsersResponse.from_dict)

    async def bulk_block(
        self,
        *,
        user_id: str,
        body: ModelsListBlockedPlayerRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Blocks players in bulk for a specified user

        Bulk block player in a namespace by list of user id

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PLAYER:BLOCK [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/users/{userId}/bulk/block"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_unblock(
        self,
        *,
        user_id: str,
        body: ModelsListUnblockPlayerRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes blocked players in bulk for a specified user

        Bulk unblock player in a namespace by list of user id

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PLAYER:BLOCK [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/player/namespaces/{namespace}/users/{userId}/bulk/unblock"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
