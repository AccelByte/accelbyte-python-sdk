# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    BulkUserProgressionRequest,
    ClaimableRewards,
    ClaimableUserSeasonInfo,
    ExpGrantHistoryPagingSlicedResult,
    ListUserSeasonInfoPagingSlicedResult,
    Ownership,
    ReasonTagsResult,
    UserExpGrant,
    UserRewardClaim,
    UserSeasonSummary,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ProgressResource:
    """Public progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_current_season(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ClaimableUserSeasonInfo]:
        """Retrieves the current user's season data

        Retrieves the current season data for the user. Auto-enrolls the user if no active user season exists but a published season is active.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/public/namespaces/{namespace}/users/{userId}/seasons/current/data"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClaimableUserSeasonInfo.from_dict)

    async def claim_rewards(
        self,
        *,
        user_id: str,
        body: UserRewardClaim | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[ClaimableRewards]:
        """Claims a tier reward

        Claims a reward for the specified tier in the current season.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/public/namespaces/{namespace}/users/{userId}/seasons/current/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClaimableRewards.from_dict)

    async def bulk_claim_rewards(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ClaimableRewards]:
        """Claims all remaining tier rewards

        Claims all unclaimed rewards across all tiers in the current season.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/public/namespaces/{namespace}/users/{userId}/seasons/current/rewards/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClaimableRewards.from_dict)

    async def get_season(
        self,
        *,
        season_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ClaimableUserSeasonInfo]:
        """Retrieves a user's data for a specific season

        Retrieves season data for the specified user and season.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/public/namespaces/{namespace}/users/{userId}/seasons/{seasonId}/data"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClaimableUserSeasonInfo.from_dict)


class AdminProgressResource:
    """Admin progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_bulk(
        self,
        *,
        body: BulkUserProgressionRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserSeasonSummary]]:
        """Retrieves current season progression for a batch of users

        Retrieves the current season progression for a batch of users. Excludes publisher namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/seasons/current/users/bulk/progression"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [UserSeasonSummary.from_dict(x) for x in d])

    async def list_participated_seasons(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ListUserSeasonInfoPagingSlicedResult]:
        """Retrieves a user's participated season data

        Retrieves season data for seasons the user has participated in. Excludes publisher namespaces. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ListUserSeasonInfoPagingSlicedResult.from_dict)

    async def grant_experience(
        self,
        *,
        user_id: str,
        body: UserExpGrant | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserSeasonSummary]:
        """Grants experience points to a user

        Grants experience points to a user in the current season. Auto-enrolls the user if no active user season exists but a published season is active.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/exp"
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

    async def check_season_ownership(
        self,
        *,
        user_id: str,
        pass_codes: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[Ownership]:
        """Checks ownership of any season pass

        Checks whether the user owns any of the specified pass codes in the current season. Intended for internal service communication only.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            pass_codes: List of pass codes to check ownership for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/passes/ownership/any"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if pass_codes is not None:
            for item in pass_codes:
                builder = builder.with_query_param("passCodes", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, Ownership.from_dict)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[UserSeasonSummary]:
        """Retrieves the current user's season progression

        Retrieves the current season progression for the specified user. Excludes publisher namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/progression"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserSeasonSummary.from_dict)

    async def reset(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Resets user data in the current season

        Resets a user's data in the current season. Rewarded entitlements are not revoked. Available in test environments only; not permitted in live namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/current/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_experience_history(
        self,
        *,
        user_id: str,
        from_: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        season_id: str | None = None,
        source: str | None = None,
        tags: list[str] | None = None,
        to: str | None = None,
        namespace: str | None = None,
    ) -> Result[ExpGrantHistoryPagingSlicedResult]:
        """Lists a user's season experience acquisition history

        Lists the user's experience acquisition history. Defaults to the current active season. Excludes publisher namespaces. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            from_: Section active range time start , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            season_id: If not provide, will query current season
            source: Exp grant source
            tags: Exp grant tags
            to: Section active range time end, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/exp/history"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if from_ is not None:
            builder = builder.with_query_param("from", from_)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if season_id is not None:
            builder = builder.with_query_param("seasonId", season_id)
        if source is not None:
            builder = builder.with_query_param("source", source)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        if to is not None:
            builder = builder.with_query_param("to", to)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ExpGrantHistoryPagingSlicedResult.from_dict)

    async def list_experience_history_tags(
        self,
        *,
        user_id: str,
        season_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ReasonTagsResult]:
        """Lists reason tags for a user's experience history

        Lists the reason tags used in the user's experience acquisition history. Defaults to the current active season.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            season_id: If not provide, will query current season
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/exp/history/tags"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if season_id is not None:
            builder = builder.with_query_param("seasonId", season_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ReasonTagsResult.from_dict)

    async def get_season(
        self,
        *,
        season_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ClaimableUserSeasonInfo]:
        """Retrieves a user's data for a specific season

        Retrieves season data for the specified user and season. Excludes publisher namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:SEASONPASS [READ]

        Args:
            namespace: Game namespace
            season_id: Unique identifier of the season.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/seasonpass/admin/namespaces/{namespace}/users/{userId}/seasons/{seasonId}/data"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("seasonId", season_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClaimableUserSeasonInfo.from_dict)
