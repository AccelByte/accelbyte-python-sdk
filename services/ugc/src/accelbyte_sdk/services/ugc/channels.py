# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsChannelRequest,
    ModelsChannelResponse,
    ModelsPaginatedGetChannelResponse,
    ModelsPublicChannelRequest,
    ModelsUpdateChannelRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ChannelsResource:
    """Public channels endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetChannelResponse]:
        """Lists channels for a user

        Get user channel paginated

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CHANNEL [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            name: Likes filter by channel name
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGetChannelResponse.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: ModelsPublicChannelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChannelResponse]:
        """Creates a channel for a user

        Create user channel

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CHANNEL [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelResponse.from_dict)

    async def update(
        self,
        *,
        channel_id: str,
        user_id: str,
        body: ModelsUpdateChannelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChannelResponse]:
        """Updates a user's channel

        Update user channel

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CHANNEL [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelResponse.from_dict)

    async def delete(
        self,
        *,
        channel_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a channel for a user

        Delete user channel

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CHANNEL [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminChannelsResource:
    """Admin channels endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetChannelResponse]:
        """Lists channels in the namespace

        Get official channel paginated

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGetChannelResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsChannelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChannelResponse]:
        """Creates a channel in the namespace

        Create official channel

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelResponse.from_dict)

    async def update(
        self,
        *,
        channel_id: str,
        body: ModelsUpdateChannelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChannelResponse]:
        """Updates a channel in the namespace

        Update official channel

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [UPDATE]

        Args:
            channel_id: Unique identifier of the channel to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelResponse.from_dict)

    async def delete(
        self,
        *,
        channel_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a channel from the namespace

        Delete official channel

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [DELETE]

        Args:
            channel_id: Unique identifier of the channel to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_user(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetChannelResponse]:
        """Lists channels for a user

        Get user channel paginated

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            name: Likes filter by channel name
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGetChannelResponse.from_dict)

    async def update_user(
        self,
        *,
        channel_id: str,
        user_id: str,
        body: ModelsUpdateChannelRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsChannelResponse]:
        """Updates a user's channel

        Update user channel

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [UPDATE]

        Args:
            channel_id: Unique identifier of the channel to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChannelResponse.from_dict)

    async def delete_user(
        self,
        *,
        channel_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a channel for a user

        Delete user channel

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CHANNEL [DELETE]

        Args:
            channel_id: Unique identifier of the channel to delete.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
