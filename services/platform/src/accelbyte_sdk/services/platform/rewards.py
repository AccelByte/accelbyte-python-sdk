# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ConditionMatchResult,
    DeleteRewardConditionRequest,
    EventPayload,
    RewardCreate,
    RewardInfo,
    RewardPagingSlicedResult,
    RewardUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class RewardsResource:
    """Public rewards endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_by_code(
        self,
        *,
        reward_code: str,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Retrieves a reward by its code

        Retrieves a reward by its reward code.

        Required permission: NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            reward_code: Reward code to look up.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/rewards/byCode"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("rewardCode", reward_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def list(
        self,
        *,
        event_topic: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[RewardPagingSlicedResult]:
        """Queries rewards by criteria

        Queries rewards by criteria. Returns paginated results using offset and limit.

        Required permission: NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            event_topic: Filters rewards by event topic.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results (e.g., createdAt:asc, rewardCode:desc).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/rewards/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if event_topic is not None:
            builder = builder.with_query_param("eventTopic", event_topic)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardPagingSlicedResult.from_dict)

    async def get(
        self,
        *,
        reward_id: str,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Retrieves a reward by its identifier

        Retrieves a reward by its identifier.

        Required permission: NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/rewards/{rewardId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)


class AdminRewardsResource:
    """Admin rewards endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: RewardCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Creates a reward

        Creates a reward with the specified code, conditions, and reward items. Acceptable values for rewardItem identityType are ITEM_ID and ITEM_SKU.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def list(
        self,
        *,
        event_topic: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[RewardPagingSlicedResult]:
        """Queries rewards by criteria

        Queries rewards in the namespace by event topic. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            event_topic: Event topic to filter rewards by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default is namespace:asc,rewardCode:asc, allow values: [namespace, namespace:asc, namespace:desc, rewardCode, rewardCode:asc, rewardCode:desc, createdAt:asc, createdAt:desc],and support sort group, eg: sortBy=namespace:asc,rewardCode:asc
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/byCriteria"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if event_topic is not None:
            builder = builder.with_query_param("eventTopic", event_topic)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardPagingSlicedResult.from_dict)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports all reward configurations for a namespace

        Exports reward configurations for the namespace into a JSON file.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def import_(
        self,
        *,
        replace_existing: bool,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Imports reward configurations for a namespace

        Imports reward configurations for the namespace from a JSON file. Set replaceExisting to true to overwrite rewards with matching codes.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [CREATE]

        Args:
            namespace: Game namespace
            replace_existing: Whether to overwrite existing rewards with matching codes.
            file: JSON file containing reward configurations to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("replaceExisting", replace_existing)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        reward_id: str,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Retrieves a reward by identifier

        Retrieves a reward by its identifier.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/{rewardId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def update(
        self,
        *,
        reward_id: str,
        body: RewardUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Updates a reward

        Updates reward properties including conditions and reward items. Acceptable values for rewardItem identityType are ITEM_ID and ITEM_SKU.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [UPDATE]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier to update.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/{rewardId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def delete(
        self,
        *,
        reward_id: str,
        namespace: str | None = None,
    ) -> Result[RewardInfo]:
        """Deletes a reward permanently

        Deletes the specified reward permanently.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [DELETE]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/{rewardId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RewardInfo.from_dict)

    async def match_event(
        self,
        *,
        reward_id: str,
        body: EventPayload | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ConditionMatchResult]:
        """Checks if an event matches a reward condition

        [TEST FACILITY ONLY] Forbidden in live environment. Other detail info: Returns: match result

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [READ]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier to check the condition for.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/{rewardId}/match"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ConditionMatchResult.from_dict)

    async def delete_condition(
        self,
        *,
        reward_id: str,
        body: DeleteRewardConditionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a reward condition record

        Deletes a reward condition record by reward ID and optional condition name. For test use only; forbidden in live environments.

        Required permission: ADMIN:NAMESPACE:{namespace}:REWARD [DELETE]

        Args:
            namespace: Game namespace
            reward_id: Reward identifier.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/rewards/{rewardId}/record"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("rewardId", reward_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
