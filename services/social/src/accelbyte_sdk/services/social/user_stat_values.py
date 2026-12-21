# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ADTOObjectForResettingUserStatItems,
    ADTOObjectForUserStatItemValue,
    BulkStatItemCreate,
    BulkStatItemInc,
    BulkStatItemReset,
    BulkStatItemUpdate,
    BulkStatOperationResult,
    BulkUserStatItemByStatCodes,
    BulkUserStatItemInc,
    BulkUserStatItemReset,
    BulkUserStatItemUpdate,
    StatItemInc,
    StatItemIncResult,
    StatItemUpdate,
    StatItemValuePagingSlicedResult,
    StatResetInfo,
    UserStatItemInfo,
    UserStatItemPagingSlicedResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserStatValuesResource:
    """Public user-stat-values endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_for_users(
        self,
        *,
        stat_code: str,
        user_ids: str,
        namespace: str | None = None,
    ) -> Result[list[UserStatItemInfo]]:
        """Retrieves stat item values for users in bulk

        Retrieves stat item values for users in a namespace, filtered by a stat code.

        Required permission: NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: Stat code identifying the stat items to retrieve.
            user_ids: Comma separated user Ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statitems/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("statCode", stat_code)
        builder = builder.with_query_param("userIds", user_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [UserStatItemInfo.from_dict(x) for x in d])

    async def bulk_set_for_users(
        self,
        *,
        body: list[BulkUserStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Replaces stat item values for users in bulk

        Replaces stat item values for users in bulk. Each entry specifies the user and the exact stat code value to set.

        Required permission: NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_update_for_users_v1(
        self,
        *,
        body: list[BulkUserStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates stat item values for users in bulk

        Updates stat item values for users in bulk. Each entry specifies the user and the stat code value to apply.

        Required permission: NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_update_for_users_v1 is deprecated: use bulk_update_for_users() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_reset_for_users(
        self,
        *,
        body: list[BulkUserStatItemReset] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Resets stat item values for users in bulk

        Resets stat item values for users in bulk. Each stat item is reset to its default value as defined in the statistic configuration.

        Required permission: NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statitems/value/reset/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def list_my(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: list[str] | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatItemPagingSlicedResult]:
        """Lists the current user's stat items

        Public list all statItems by pagination. Other detail info: Returns: stat items

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `statCode`, `statCode:asc`, `statCode:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/me/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatItemPagingSlicedResult.from_dict)

    async def bulk_get_my(
        self,
        *,
        additional_key: str | None = None,
        stat_codes: list[str] | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Lists the current user's stat item values in bulk

        Lists all stat item values for the current user. Unrecognised stat codes are silently ignored. Stat items not yet initialized return their default value.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            additional_key: Secondary identifier for scoping stat item lookups.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/me/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: str | None = None,
        tags: str | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatItemPagingSlicedResult]:
        """Lists a user's stat items

        Public list all statItems by pagination. Other detail info: Returns: stat items

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `statCode`, `statCode:asc`, `statCode:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatItemPagingSlicedResult.from_dict)

    async def bulk_create(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemCreate] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Creates stat items for a user in bulk

        Bulk create statItems. Other detail info: Returns: bulk created result

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_get_v1(
        self,
        *,
        user_id: str,
        additional_key: str | None = None,
        stat_codes: list[str] | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Lists a user's stat item values in bulk

        Lists all stat item values for the specified user. Unrecognised stat codes are silently ignored. Stat items not yet initialized return their default value.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item lookups.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        warnings.warn(
            "bulk_get_v1 is deprecated: use bulk_get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def bulk_set(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Replaces a user's stat item values in bulk

        Public bulk update user's statitems value. Other detail info: Returns: bulk updated result

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_update_user(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates a user's stat item values in bulk

        Public bulk update user's statitems value. Other detail info: Returns: bulk updated result

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_reset(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemReset] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Resets a user's stat item values to defaults in bulk

        Public bulk reset user's statitems value for given namespace and user.
        Other detail info:
        + *Returns*: bulk updated result

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/statitems/value/reset/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def create(
        self,
        *,
        stat_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a stat item for a user

        Create user's statItem. Other detail info: Returns: created user's statItem

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [CREATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat item to create.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete(
        self,
        *,
        stat_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's stat item

        Delete user's statItems given stat code. Other detail info: Returns: no content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [DELETE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat item to delete.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def set(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatItemInc | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Replaces a user's stat item value

        Public update user's statitem value. Other detail info: Returns: updated user's statItem

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: Stat code identifying which stat item to replace.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)

    async def update_v1(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatItemInc | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Updates a user's stat item value

        Public update user's statitem value. Other detail info: Returns: updated user's statItem

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: Stat code identifying which stat item to update.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_v1 is deprecated: use update() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)

    async def reset(
        self,
        *,
        stat_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Resets a user's stat item to its default value

        Reset user's statitem value for a given namespace and user.
        User's statitem value will be reset to the default value defined in the statistic configuration.

        Other detail info:
        + *Returns*: updated user's statItem

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat item to reset.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)

    async def bulk_update_for_users(
        self,
        *,
        body: list[BulkUserStatItemUpdate] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates stat item values for users in bulk

        Updates stat item values for users in bulk using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). Each userId + statCode combination in the request must be unique to avoid race conditions; do not include duplicate entries for the same user and stat code with different strategies in the same request.

        Required permission: NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/public/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_get(
        self,
        *,
        user_id: str,
        additional_key: str | None = None,
        stat_codes: list[str] | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Lists a user's stat item values in bulk

        Lists all stat item values for the specified user. Unrecognised stat codes are silently ignored. Stat items not yet initialized return their default value.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item queries.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v2/public/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def bulk_update(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemUpdate] | list[dict[str, Any]],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates a user's stat item values in bulk

        Updates a user's stat item values in bulk using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). When you specify `additionalKey`, stat items use the key `userId_additionalKey`, enabling character-level stat tracking.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item updates. When specified, the system stores stat items under the key `userId_additionalKey`.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/public/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def update(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatItemUpdate | dict[str, Any],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Updates a user's stat item value

        Updates a stat item value for a user using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). When you specify `additionalKey`, the stat item uses the key `userId_additionalKey`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat item to update.
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping the stat item update. When specified, the stat item uses the key `userId_additionalKey`.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/public/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)


class AdminUserStatValuesResource:
    """Admin user-stat-values endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_for_users(
        self,
        *,
        stat_code: str,
        user_ids: str,
        namespace: str | None = None,
    ) -> Result[list[UserStatItemInfo]]:
        """Retrieves stat item values for users in bulk

        Retrieves stat item values for users by stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: The stat code to filter results by.
            user_ids: Comma separated user Ids
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statitems/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("statCode", stat_code)
        builder = builder.with_query_param("userIds", user_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [UserStatItemInfo.from_dict(x) for x in d])

    async def bulk_set_for_users(
        self,
        *,
        body: list[BulkUserStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Replaces stat item values for users in bulk

        Replaces stat item values for users in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_update_for_users_v1(
        self,
        *,
        body: list[BulkUserStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates stat item values for users in bulk

        Updates stat item values for users in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_update_for_users_v1 is deprecated: use bulk_update_for_users() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_get_by_code_v1(
        self,
        *,
        stat_code: str,
        user_ids: list[str],
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Retrieves stat item values for users, returning defaults for missing items

        Retrieves stat item values for users by stat code. Returns the default value for any user who does not have a stat item for the specified stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: The stat code to retrieve values for.
            user_ids: The list of user IDs to retrieve stat item values for.
        """
        warnings.warn(
            "bulk_get_by_code_v1 is deprecated: use bulk_get_by_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statitems/value/bulk/getOrDefault"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("statCode", stat_code)
        for item in user_ids:
            builder = builder.with_query_param("userIds", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def bulk_reset_for_users(
        self,
        *,
        body: list[BulkUserStatItemReset] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Resets stat item values to defaults for users in bulk

        Resets stat item values for users to the default value defined in the stat configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statitems/value/reset/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def get(
        self,
        *,
        stat_code: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatItemValuePagingSlicedResult]:
        """Retrieves stat item values for users by stat code

        Retrieves stat item values for all users by stat code, returning paginated results. Use `limit` and `offset` to navigate pages.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            stat_code: The stat code to retrieve values for.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default is value:desc, allowed values: [value, value:asc, value:desc]
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemValuePagingSlicedResult.from_dict)

    async def list_v1(
        self,
        *,
        user_id: str,
        is_public: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        stat_codes: str | None = None,
        tags: str | None = None,
        namespace: str | None = None,
    ) -> Result[UserStatItemPagingSlicedResult]:
        """Lists a user's stat items

        Lists a user's stat items, returning paginated results. Use `limit` and `offset` to navigate pages.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            is_public: Filters results by visibility. When omitted, returns all stat items. Set to `false` to return only private stat items; set to `true` to return only public stat items.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Default is updatedAt:asc, allow values: [statCode, statCode:asc, statCode:desc, createdAt, createdAt:asc, createdAt:desc, updatedAt, updatedAt:asc, updatedAt:desc],and support sort group, eg: sortBy=statCode:asc,createdAt:desc.
            stat_codes: Comma-separated stat codes to filter results by.
            tags: Comma-separated tags to filter results by.
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if is_public is not None:
            builder = builder.with_query_param("isPublic", is_public)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if stat_codes is not None:
            builder = builder.with_query_param("statCodes", stat_codes)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserStatItemPagingSlicedResult.from_dict)

    async def bulk_create(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemCreate] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Creates stat items for a user in bulk

        Creates stat items for a user in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statitems/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_set(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Replaces a user's stat item values in bulk

        Replaces a user's stat item values in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_update_user(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemInc] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates a user's stat item values in bulk

        Updates a user's stat item values in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_reset_v1(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemReset] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Resets a user's stat item values to defaults in bulk

        Resets a user's stat item values to their defaults in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "bulk_reset_v1 is deprecated: use bulk_reset() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/statitems/value/reset/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def create(
        self,
        *,
        stat_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a stat item for a user

        Creates a stat item for a user with the specified stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [CREATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat to create a stat item for.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_v1(
        self,
        *,
        stat_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's stat items

        Intended for testing. Use this operation for test cleanup only. Deletes a user's stat items for the specified stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [DELETE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat items to delete.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_v1 is deprecated: use delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_v1(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatItemInc | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Updates a user's stat item value

        Updates a user's stat item value for the specified stat code.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat item to update.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_v1 is deprecated: use update() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)

    async def reset(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatResetInfo | dict[str, Any],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Resets a user's stat item value to its default

        Resets a user's stat item value to the default value defined in the stat configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code of the stat item to reset.
            user_id: AccelByte user ID
            additional_key: An optional secondary key for identifying a specific stat item variant to reset.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)

    async def bulk_update_for_users(
        self,
        *,
        body: list[BulkUserStatItemUpdate] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates stat item values for users in bulk

        Updates stat item values for users in bulk using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). Each userId + statCode combination in the request must be unique to avoid race conditions; do not include duplicate entries for the same user and stat code with different strategies in the same request.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_get_by_code(
        self,
        *,
        stat_code: str,
        user_ids: list[str],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Retrieves stat item values for users in bulk by stat code

        Retrieves stat item values for users in a namespace, filtered by a stat code. Returns the default value for users who have not yet initialised the stat item.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            additional_key: Secondary identifier for scoping stat item queries.
            stat_code: Identifies the stat item to retrieve values for.
            user_ids: List of user IDs whose stat item values to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/statitems/value/bulk/getOrDefault"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        builder = builder.with_query_param("statCode", stat_code)
        for item in user_ids:
            builder = builder.with_query_param("userIds", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def list(
        self,
        *,
        user_id: str,
        additional_key: str | None = None,
        stat_codes: list[str] | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Lists a user's stat item values (legacy)

        Lists all stat item values for the specified user. Deprecated — use the POST getOrDefault operation instead. Unrecognised stat codes are silently ignored. Stat items not yet initialized return their default value.

        Required permission: ADMIN:NAMESPACE:{namespace}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item queries.
            stat_codes: Filters results to the specified stat codes.
            tags: Filters results by the specified tags.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        if stat_codes is not None:
            for item in stat_codes:
                builder = builder.with_query_param("statCodes", item)
        if tags is not None:
            for item in tags:
                builder = builder.with_query_param("tags", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def bulk_update(
        self,
        *,
        user_id: str,
        body: list[BulkStatItemUpdate] | list[dict[str, Any]],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Updates a user's stat item values in bulk

        Updates a user's stat item values in bulk using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). When you specify `additionalKey`, stat items use the key `userId_additionalKey`, enabling character-level stat tracking. Avoid duplicate `statCode` entries with different strategies in the same request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item updates. When specified, the system stores stat items under the key `userId_additionalKey`.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/statitems/value/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def bulk_get(
        self,
        *,
        user_id: str,
        body: BulkUserStatItemByStatCodes | dict[str, Any],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ADTOObjectForUserStatItemValue]]:
        """Retrieves a user's stat item values in bulk by stat code

        Retrieves stat item values for a user by stat code. Returns the default value for stats that the user has not yet initialised. Accepts up to 20 stat codes per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item queries.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/statitems/value/bulk/getOrDefault"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ADTOObjectForUserStatItemValue.from_dict(x) for x in d],
        )

    async def bulk_reset(
        self,
        *,
        user_id: str,
        body: list[ADTOObjectForResettingUserStatItems] | list[dict[str, Any]],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[BulkStatOperationResult]]:
        """Resets a user's stat item values to defaults in bulk

        Bulk reset user's statitem values for given namespace and user.
        Other detail info:
        + *Returns*: bulk updated result

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping stat item resets.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/statitems/value/reset/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [BulkStatOperationResult.from_dict(x) for x in d]
        )

    async def delete(
        self,
        *,
        stat_code: str,
        user_id: str,
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes stat items for a user

        Deletes stat items for a user with the given stat code. When you specify `additionalKey`, the system deletes only stat items matching that key; otherwise it deletes all stat items for the user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [DELETE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat items to delete.
            user_id: AccelByte user ID
            additional_key: Scopes deletion to stat items matching this key. If omitted, the operation deletes all stat items for the user under the given stat code.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        stat_code: str,
        user_id: str,
        body: StatItemUpdate | dict[str, Any],
        additional_key: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatItemIncResult]:
        """Updates a user's stat item value

        Updates a stat item value for a user using a specified update strategy. Supported strategies: `OVERRIDE` (set to new value), `INCREMENT` (add the value), `MAX` (set if larger), `MIN` (set if smaller). When you specify `additionalKey`, the stat item uses the key `userId_additionalKey`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:STATITEM [UPDATE]

        Args:
            namespace: Game namespace
            stat_code: The stat code identifying the stat item to update.
            user_id: AccelByte user ID
            additional_key: Secondary identifier for scoping the stat item update. When specified, the stat item uses the key `userId_additionalKey`.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v2/admin/namespaces/{namespace}/users/{userId}/stats/{statCode}/statitems/value"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("statCode", stat_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if additional_key is not None:
            builder = builder.with_query_param("additionalKey", additional_key)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatItemIncResult.from_dict)
