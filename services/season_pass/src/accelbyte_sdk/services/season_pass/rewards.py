# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RewardCreate,
    RewardInfo,
    RewardUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRewardsResource:
    """Admin rewards endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        season_id: str,
        q: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[RewardInfo]]:
        """Lists all rewards for a season

        Lists all rewards for a season. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
            q: Filters rewards by name. Performs a partial match on the reward name.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        if q is not None:
            builder = builder.with_query_param("q", q)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [RewardInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        season_id: str,
        body: RewardCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Creates a reward for a season

        Creates a reward for a draft season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [CREATE]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def get(
        self,
        *,
        code: str,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Retrieves a reward by code

        Retrieves a reward for the specified season.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            code: Reward code identifying the reward to retrieve.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/rewards/{code}"
            )
            .with_bearer_token()
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def delete(
        self,
        *,
        code: str,
        season_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a reward permanently

        Permanently deletes a reward. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [DELETE]

        Args:
            code: Reward code identifying the reward to delete.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/rewards/{code}"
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
        body: RewardUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Updates a reward

        Updates a reward. Requires the season to be in DRAFT status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [UPDATE]

        Args:
            code: Reward code identifying the reward to update.
            namespace: Game namespace
            season_id: Unique identifier of the season.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/{seasonId}/rewards/{code}"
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
        return parse(response.ok, RewardInfo.from_dict)
