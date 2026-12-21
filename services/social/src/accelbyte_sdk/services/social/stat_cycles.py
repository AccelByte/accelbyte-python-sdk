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
    BulkCycleStatsAdd,
    BulkStatCycleOperationResult,
    BulkStatCycleRequest,
    BulkStatCycleResult,
    StatCycleCreate,
    StatCycleInfo,
    StatCyclePagingSlicedResult,
    StatCycleUpdate,
    StatImportInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class StatCyclesResource:
    """Public stat-cycles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        cycle_type: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatCyclePagingSlicedResult]:
        """Lists stat cycles

        Lists stat cycles by pagination.

        Required permission: NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
            cycle_type: Filters results by cycle type.
            limit: Number of results to return
            name: Filters results by the stat cycle name.
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `start`, `start:asc`, `start:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas. Defaults to unsorted.
            status: Filters results by cycle status.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statCycles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if cycle_type is not None:
            builder = builder.with_query_param("cycleType", cycle_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCyclePagingSlicedResult.from_dict)

    async def bulk_get(
        self,
        *,
        body: BulkStatCycleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[BulkStatCycleResult]:
        """Retrieves stat cycles in bulk

        Retrieves stat cycles by their IDs.

        Required permission: NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statCycles/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkStatCycleResult.from_dict)

    async def get(
        self,
        *,
        cycle_id: str,
        namespace: str | None = None,
    ) -> Result[StatCycleInfo]:
        """Retrieves a stat cycle

        Retrieves a stat cycle by its ID.

        Required permission: NAMESPACE:{namespace}:STAT [READ]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/public/namespaces/{namespace}/statCycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCycleInfo.from_dict)


class AdminStatCyclesResource:
    """Admin stat-cycles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        cycle_type: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[StatCyclePagingSlicedResult]:
        """Lists stat cycles

        Lists stat cycles by pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
            cycle_type: Filters results by cycle type.
            limit: Number of results to return
            name: Filters results by the stat cycle name.
            offset: Number of results to skip for pagination
            sort_by: Sort order for results. Allowed values: `start`, `start:asc`, `start:desc`, `createdAt`, `createdAt:asc`, `createdAt:desc`, `updatedAt`, `updatedAt:asc`, `updatedAt:desc`. Sort fields combine with commas, e.g. `start:asc,createdAt:desc`. Defaults to unsorted.
            status: Filters results by cycle status.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if cycle_type is not None:
            builder = builder.with_query_param("cycleType", cycle_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCyclePagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: StatCycleCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatCycleInfo]:
        """Creates a stat cycle

        Creates a stat cycle. The `id` field accepts alphanumeric characters up to 32 characters; if omitted, the system generates one automatically. The `name` field must not exceed 128 characters. The `resetTime` field must be in HH:mm 24-hour format. The `resetDay` field follows ISO-8601 day numbering (1=Monday, 7=Sunday); `WEEKLY` cycles require it. The `resetDate` field (1–31) is mandatory for `MONTHLY` and `ANNUALLY` cycles. The `resetMonth` field (1–12) is mandatory for `ANNUALLY` cycles. The `seasonPeriod` field specifies the period in days (at least 1); `SEASONAL` cycles require it. The `start` and `end` fields must be RFC 3339 timestamps; `start` must be present.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCycleInfo.from_dict)

    async def bulk_get(
        self,
        *,
        body: BulkStatCycleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[BulkStatCycleResult]:
        """Retrieves stat cycles in bulk

        Retrieves stat cycles by their IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkStatCycleResult.from_dict)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[bytes]:
        """Exports all stat cycle configurations

        Exports all stat cycle configurations for the namespace to a file. The operation supports only JSON format.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/export"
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
        replace_existing: bool | None = None,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[StatImportInfo]:
        """Imports stat cycle configurations

        Imports stat cycle configurations for the namespace from a file. The operation supports only JSON format.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            namespace: Game namespace
            replace_existing: Whether to replace existing stat cycles with the same ID. Defaults to false.
            file: JSON file containing stat cycle configurations to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if replace_existing is not None:
            builder = builder.with_query_param("replaceExisting", replace_existing)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatImportInfo.from_dict)

    async def get(
        self,
        *,
        cycle_id: str,
        namespace: str | None = None,
    ) -> Result[StatCycleInfo]:
        """Retrieves a stat cycle

        Retrieves a stat cycle by its ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [READ]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCycleInfo.from_dict)

    async def update(
        self,
        *,
        cycle_id: str,
        body: StatCycleUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[StatCycleInfo]:
        """Updates a stat cycle

        Updates the configuration of an existing stat cycle.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [UPDATE]

        Args:
            cycle_id: The unique identifier of the stat cycle to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCycleInfo.from_dict)

    async def delete(
        self,
        *,
        cycle_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes stat cycle

        Deletes the stat cycle.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [DELETE]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reset(
        self,
        *,
        cycle_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Reset stat cycle

        Reset stat cycle.<br>Other detail info:<ul><li>This endpoint will reset the cycle immediately</li></ul>

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [UPDATE]

        Args:
            cycle_id: cycle id
            namespace: namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}/reset"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_add(
        self,
        *,
        cycle_id: str,
        body: BulkCycleStatsAdd | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[BulkStatCycleOperationResult]]:
        """Adds a stat cycle to stats in bulk

        Adds a stat cycle to stats in bulk.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [CREATE]

        Args:
            cycle_id: The unique identifier of the stat cycle.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}/stats/add/bulk"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [BulkStatCycleOperationResult.from_dict(x) for x in d],
        )

    async def stop(
        self,
        *,
        cycle_id: str,
        namespace: str | None = None,
    ) -> Result[StatCycleInfo]:
        """Stops a stat cycle

        Stops the stat cycle, transitioning it to a stopped state.

        Required permission: ADMIN:NAMESPACE:{namespace}:STAT [UPDATE]

        Args:
            cycle_id: The unique identifier of the stat cycle to stop.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/social/v1/admin/namespaces/{namespace}/statCycles/{cycleId}/stop"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, StatCycleInfo.from_dict)
