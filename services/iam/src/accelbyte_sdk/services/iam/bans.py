# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonBanReasons,
    AccountcommonBans,
    ModelBulkBanCreateRequest,
    ModelBulkUnbanCreateRequest,
    ModelGetUserBanV3Response,
    ModelListBulkUserBanResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminBansResource:
    """Admin bans endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(self) -> Result[AccountcommonBans]:
        """Lists all available ban types

        Ban type is the code available for ban assignment, applicable globally for any namespace.

        Required permission: ADMIN:BAN [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/bans")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonBans.from_dict)

    async def list_reasons(self) -> Result[AccountcommonBanReasons]:
        """Lists all available ban reasons

        Ban reasons is the code available to justify ban assignment, applicable globally for any namespace.

        Required permission: ADMIN:BAN [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/bans/reasons")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonBanReasons.from_dict)

    async def list_banned_users(
        self,
        *,
        active_only: bool | None = None,
        ban_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserBanV3Response]:
        """Lists users filtered by ban type

        Lists users with active bans within a namespace, filtered by ban type and status. Supports offset-based pagination using the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN [READ]

        Args:
            namespace: Game namespace
            active_only: Filter ban based on the ban status. If you set this, only active ban returned
            ban_type: Filters results by ban type code.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/bans/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if ban_type is not None:
            builder = builder.with_query_param("banType", ban_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserBanV3Response.from_dict)

    async def bulk_ban_users(
        self,
        *,
        body: ModelBulkBanCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListBulkUserBanResponse]:
        """Applies a ban to the specified users

        Bans up to 100 users with a specified ban type. Retrieve available ban types and reasons from the bans list.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/bans/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListBulkUserBanResponse.from_dict)

    async def bulk_unban_users(
        self,
        *,
        body: ModelBulkUnbanCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListBulkUserBanResponse]:
        """Removes bans from users in bulk

        Removes bans from users in bulk. The limit is 100 users per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/bans/users/disabled"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListBulkUserBanResponse.from_dict)

    async def list_types(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[AccountcommonBans]:
        """Lists ban types available in a namespace

        Ban type is the code available for ban assignment, applicable globally for any namespace.

        Required permission: ADMIN:BAN [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/bantypes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonBans.from_dict)
