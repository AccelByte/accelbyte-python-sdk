# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsDeleteBulkLeaderboardsReq,
    ModelsDeleteBulkLeaderboardsResp,
    ModelsGetAllLeaderboardConfigsPublicResp,
    ModelsGetAllLeaderboardConfigsPublicRespV1,
    ModelsGetAllLeaderboardConfigsResp,
    ModelsGetAllLeaderboardConfigsRespV1,
    ModelsGetLeaderboardConfigPublicResp,
    ModelsGetLeaderboardConfigResp,
    ModelsGetLeaderboardConfigRespV1,
    ModelsLeaderboardConfigReq,
    ModelsLeaderboardConfigReqV1,
    ModelsUpdateLeaderboardConfigReq,
    ModelsUpdateLeaderboardConfigReqV1,
    V2GetAllLeaderboardConfigsPublicResp,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LeaderboardsResource:
    """Public leaderboards endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_v1(
        self,
        *,
        is_archived: bool | None = None,
        is_deleted: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllLeaderboardConfigsPublicRespV1]:
        """Lists all leaderboard configurations in a namespace

        Lists all leaderboard configurations in the specified namespace. Use the `limit` and `offset` parameters to paginate results.

        Required client scope: social

        Args:
            namespace: Game namespace
            is_archived: Filter for archived leaderboard
            is_deleted: Filter for deleted leaderboard config
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "get_v1 is deprecated: use get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_archived is not None:
            builder = builder.with_query_param("isArchived", is_archived)
        if is_deleted is not None:
            builder = builder.with_query_param("isDeleted", is_deleted)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllLeaderboardConfigsPublicRespV1.from_dict)

    async def create(
        self,
        *,
        body: ModelsLeaderboardConfigReqV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsLeaderboardConfigReqV1]:
        """Creates a new leaderboard configuration

        Creates a new leaderboard configuration in the specified namespace. The leaderboard code must be lowercase, up to 48 characters, and the name must not exceed 128 characters. Start time must follow RFC 3339 format (for example, `2020-10-02T15:00:00.05Z`). The stat code must reference a valid statistic in the Statistics service. To enable seasonal tracking, set a season period greater than 31 days and configure the reset date (1–31), reset day (0 = Sunday through 6 = Saturday), and reset time in 24-hour HH:MM format (for example, `00:00`).

        Required permission: NAMESPACE:{namespace}:LEADERBOARD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsLeaderboardConfigReqV1.from_dict)

    async def get_v2(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[V2GetAllLeaderboardConfigsPublicResp]:
        """Lists all leaderboard configurations in a namespace

        Lists all leaderboard configurations in the specified namespace. Use the `limit` and `offset` parameters to paginate results.

        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "get_v2 is deprecated: use get() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v2/public/namespaces/{namespace}/leaderboards"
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
        return parse(response.ok, V2GetAllLeaderboardConfigsPublicResp.from_dict)

    async def list(
        self,
        *,
        is_deleted: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllLeaderboardConfigsPublicResp]:
        """Lists all leaderboard configurations in a namespace

        Lists all leaderboard configurations in the specified namespace. Use the `limit` and `offset` parameters to paginate results.

        Required client scope: social

        Args:
            namespace: Game namespace
            is_deleted: Filter for deleted leaderboard config
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_deleted is not None:
            builder = builder.with_query_param("isDeleted", is_deleted)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllLeaderboardConfigsPublicResp.from_dict)

    async def get(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigPublicResp]:
        """Retrieves a leaderboard configuration by its code

        Retrieves the leaderboard configuration identified by the specified code.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigPublicResp.from_dict)


class AdminLeaderboardsResource:
    """Admin leaderboards endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_v1(
        self,
        *,
        is_archived: bool | None = None,
        is_deleted: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllLeaderboardConfigsRespV1]:
        """Lists all leaderboard configurations in a namespace

        Lists all leaderboard configurations in the specified namespace. Use the `limit` and `offset` parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            is_archived: Filter for archived leaderboard
            is_deleted: Filter for deleted leaderboard config
            limit: Number of results to return
            offset: Number of results to skip for pagination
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
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_archived is not None:
            builder = builder.with_query_param("isArchived", is_archived)
        if is_deleted is not None:
            builder = builder.with_query_param("isDeleted", is_deleted)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllLeaderboardConfigsRespV1.from_dict)

    async def create_v1(
        self,
        *,
        body: ModelsLeaderboardConfigReqV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsLeaderboardConfigReqV1]:
        """Creates a new leaderboard configuration

        Creates a new leaderboard configuration in the specified namespace. The leaderboard code must be lowercase, up to 48 characters, and the name must not exceed 128 characters. Start time must follow RFC 3339 format (for example, `2020-10-02T15:00:00.05Z`). The stat code must reference a valid statistic in the Statistics service. To enable seasonal tracking, set a season period greater than 31 days and configure the reset date (1–31), reset day (0 = Sunday through 6 = Saturday), and reset time in 24-hour HH:MM format (for example, `00:00`).

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "create_v1 is deprecated: use create() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsLeaderboardConfigReqV1.from_dict)

    async def bulk_delete_v1(
        self,
        *,
        body: ModelsDeleteBulkLeaderboardsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsDeleteBulkLeaderboardsResp]:
        """Deletes leaderboard configurations in bulk

        Deletes leaderboard configurations in a single request. The response lists any configurations that failed to delete along with the reason for each failure.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_delete_v1 is deprecated: use bulk_delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/delete"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDeleteBulkLeaderboardsResp.from_dict)

    async def get_v1(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigRespV1]:
        """Retrieves a leaderboard configuration by its code

        Retrieves the leaderboard configuration identified by the specified code.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        warnings.warn(
            "get_v1 is deprecated: use get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigRespV1.from_dict)

    async def update_v1(
        self,
        *,
        leaderboard_code: str,
        body: ModelsUpdateLeaderboardConfigReqV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigRespV1]:
        """Updates a leaderboard configuration by its code

        Updates the leaderboard configuration identified by the specified code. The name must not exceed 128 characters. Start time must follow RFC 3339 format (for example, `2020-10-02T15:00:00.05Z`). To enable seasonal tracking, set a season period greater than 31 days and configure the reset date (1–31), reset day (0 = Sunday through 6 = Saturday), and reset time in 24-hour HH:MM format (for example, `00:00`).

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        warnings.warn(
            "update_v1 is deprecated: use update() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigRespV1.from_dict)

    async def delete_v1(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a leaderboard configuration by its code

        Deletes the leaderboard configuration identified by the specified code.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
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
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_permanent_v1(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a leaderboard configuration and all its data permanently

        [Test Facility Only] Permanently deletes the leaderboard configuration and all associated data. Only available in development environments; use the archive operation instead for production use.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD:HARDDELETE [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        warnings.warn(
            "delete_permanent_v1 is deprecated: use delete_permanent() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/hard"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        is_deleted: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetAllLeaderboardConfigsResp]:
        """Lists all leaderboard configurations in a namespace

        Lists all leaderboard configurations in the specified namespace. Use the `limit` and `offset` parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            is_deleted: Filter for deleted leaderboard config
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_deleted is not None:
            builder = builder.with_query_param("isDeleted", is_deleted)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetAllLeaderboardConfigsResp.from_dict)

    async def create(
        self,
        *,
        body: ModelsLeaderboardConfigReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigResp]:
        """Creates a new leaderboard configuration

        Creates a new leaderboard configuration in the specified namespace. The leaderboard code must be lowercase, up to 48 characters. Requires a name (up to 128 characters); description is optional (up to 2048 characters). Set `allTime` to true to enable all-time rankings, and `descending` to control sort order. The `statCode` must reference a valid statistic in the Statistics service, and `cycleIds` specifies the statistic cycle IDs to track.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigResp.from_dict)

    async def bulk_delete(
        self,
        *,
        body: ModelsDeleteBulkLeaderboardsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsDeleteBulkLeaderboardsResp]:
        """Deletes leaderboard configurations in bulk

        Deletes leaderboard configurations in a single request. The response lists any configurations that failed to delete along with the reason for each failure.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/delete"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDeleteBulkLeaderboardsResp.from_dict)

    async def get(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigResp]:
        """Retrieves a leaderboard configuration by its code

        Retrieves the leaderboard configuration identified by the specified code.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigResp.from_dict)

    async def update(
        self,
        *,
        leaderboard_code: str,
        body: ModelsUpdateLeaderboardConfigReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardConfigResp]:
        """Updates a leaderboard configuration by its code

        Updates the leaderboard configuration identified by the specified code. Requires a name (up to 128 characters); description is optional (up to 2048 characters). Set `allTime` to true to enable all-time rankings, and `descending` to control sort order. The `statCode` must reference a valid statistic in the Statistics service, and `cycleIds` specifies the statistic cycle IDs to track.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [UPDATE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardConfigResp.from_dict)

    async def delete(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a leaderboard configuration by its code

        Deletes the leaderboard configuration identified by the specified code.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_permanent(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a leaderboard configuration and all its data permanently

        [Test Facility Only] Permanently deletes the leaderboard configuration and all associated data. Only available in development environments; use the archive operation instead for production use.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/hard"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
