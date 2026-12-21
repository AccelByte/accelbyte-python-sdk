# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PassCreate,
    PassInfo,
    PassUpdate,
    UserPassGrant,
    UserSeasonSummary,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPassesResource:
    """Admin passes endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[list[PassInfo]]:
        """Lists all passes for a season

        Lists all passes for a season. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/passes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [PassInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        season_id: str,
        body: PassCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[PassInfo]:
        """Creates a pass for a season

        Creates a pass for a draft season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [CREATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/passes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PassInfo.from_dict)

    async def get(
        self,
        *,
        code: str,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[PassInfo]:
        """Retrieves a pass by code

        Retrieves a pass for the specified season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            code: Pass code identifying the pass to retrieve.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/passes/{code}"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PassInfo.from_dict)

    async def delete(
        self,
        *,
        code: str,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a pass permanently

        Permanently deletes a pass. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [DELETE]

        Args:
            code: Pass code identifying the pass to delete.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/passes/{code}"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        code: str,
        season_id: str,
        body: PassUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[PassInfo]:
        """Updates a pass

        Updates a pass. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            code: Pass code identifying the pass to update.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/passes/{code}"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PassInfo.from_dict)

    async def grant(
        self,
        *,
        user_id: str,
        body: UserPassGrant | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserSeasonSummary]:
        """Grants a pass to a user

        Grants a pass to a user in the current season. Auto-enrolls the user if no active user season exists but a published season is active.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/passes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserSeasonSummary.from_dict)
