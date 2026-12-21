# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsArchiveLeaderboardReq,
    ModelsArchiveLeaderboardSignedURLResponse,
    ModelsGetLeaderboardRankingResp,
    V2GetPublicLeaderboardRankingResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GlobalRankingsResource:
    """Public global-rankings endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_all_time_v1(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves all-time leaderboard ranking data

        Retrieves rankings from the all-time leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_all_time_v1 is deprecated: use list_all_time() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/alltime"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def get_snapshot_url(
        self,
        *,
        leaderboard_code: str,
        leaderboard_codes: str,
        slug: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsArchiveLeaderboardSignedURLResponse]]:
        """Retrieves signed download URLs for archived all-time leaderboard ranking data

        Retrieves signed download URLs for archived all-time leaderboard ranking data. Accepts leaderboard codes as a comma-separated list.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            slug: Slug variant of the leaderboard to retrieve archived data for.
            leaderboard_codes: List of leaderboard codes split by comma
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/archived"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if slug is not None:
            builder = builder.with_query_param("slug", slug)
        builder = builder.with_query_param("leaderboardCodes", leaderboard_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                ModelsArchiveLeaderboardSignedURLResponse.from_dict(x) for x in d
            ],
        )

    async def list_month(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-month leaderboard ranking data

        Retrieves rankings from the current-month leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/month"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_season(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-season leaderboard ranking data

        Retrieves rankings from the current-season leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/season"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_today(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves today's leaderboard ranking data

        Retrieves rankings from today's leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/today"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_week(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-week leaderboard ranking data

        Retrieves rankings from the current-week leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/week"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_all_time_v2(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[V2GetPublicLeaderboardRankingResponse]:
        """Retrieves all-time leaderboard ranking data

        Retrieves rankings from the all-time leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_all_time_v2 is deprecated: use list_all_time() instead. This is API v2, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v2/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/alltime"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, V2GetPublicLeaderboardRankingResponse.from_dict)

    async def list_all_time(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves all-time leaderboard ranking data

        Retrieves rankings from the all-time leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/alltime"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_cycle(
        self,
        *,
        cycle_id: str,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves ranking data for a leaderboard cycle

        Retrieves rankings for the specified leaderboard cycle. Use `limit` and `offset` to paginate results.

        Required client scope: social

        Args:
            cycle_id: Unique identifier of the leaderboard cycle.
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/public/namespaces/{namespace}/leaderboards/{leaderboardCode}/cycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)


class AdminGlobalRankingsResource:
    """Admin global-rankings endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_snapshot_url(
        self,
        *,
        leaderboard_codes: str,
        slug: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsArchiveLeaderboardSignedURLResponse]]:
        """Retrieves signed download URLs for archived all-time leaderboard ranking data

        Retrieves signed download URLs for archived all-time leaderboard ranking data. Accepts leaderboard codes as a comma-separated list.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            slug: Slug variant of the leaderboard to retrieve archived data for.
            leaderboard_codes: List of leaderboard codes split by comma
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/archived"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if slug is not None:
            builder = builder.with_query_param("slug", slug)
        builder = builder.with_query_param("leaderboardCodes", leaderboard_codes)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                ModelsArchiveLeaderboardSignedURLResponse.from_dict(x) for x in d
            ],
        )

    async def snapshot(
        self,
        *,
        body: ModelsArchiveLeaderboardReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates ranking data archives for the specified leaderboards

        Archives ranking data for the specified leaderboard codes. This is a bulk operation that removes all leaderboard data for each slug, removes the leaderboard code from stat mapping, and removes the leaderboard from the reset queue.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/archived"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_all_time_v1(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves all-time leaderboard ranking data

        Retrieves rankings from the all-time leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_all_time_v1 is deprecated: use list_all_time() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/alltime"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_month(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-month leaderboard ranking data

        Retrieves rankings from the current-month leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/month"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def reset_v1(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes all user rankings for a leaderboard

        Deletes all user rankings for the specified leaderboard code. Warning: This action permanently deletes all ranking data. Make sure to back up anything important before continuing.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        warnings.warn(
            "reset_v1 is deprecated: use reset() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/reset"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_season(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-season leaderboard ranking data

        Retrieves rankings from the current-season leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/season"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_today(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves today's leaderboard ranking data

        Retrieves rankings from today's leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/today"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_week(
        self,
        *,
        leaderboard_code: str,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves current-week leaderboard ranking data

        Retrieves rankings from the current-week leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v1/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/week"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_all_time(
        self,
        *,
        leaderboard_code: str,
        include_hidden_users: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves all-time leaderboard ranking data

        Retrieves rankings from the all-time leaderboard for the specified code. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            include_hidden_users: Whether to include hidden users in ranking list. Omit to follow leaderboard config enableServerHiddenFilter, true to always include, false to always exclude.
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/alltime"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if include_hidden_users is not None:
            builder = builder.with_query_param(
                "includeHiddenUsers", include_hidden_users
            )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def list_cycle(
        self,
        *,
        cycle_id: str,
        leaderboard_code: str,
        include_hidden_users: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        previous_version: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetLeaderboardRankingResp]:
        """Retrieves ranking data for a leaderboard cycle

        Retrieves rankings for the specified leaderboard cycle. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [READ]
        Required client scope: social

        Args:
            cycle_id: Unique identifier of the leaderboard cycle.
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
            include_hidden_users: Whether to include hidden users in ranking list. Omit to follow leaderboard config enableServerHiddenFilter, true to always include, false to always exclude.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            previous_version: Version of leaderboard data to retrieve. When greater than 0, returns historical data that many versions back (for example, `1` returns the previous version). Currently supports up to 1 previous version. Defaults to `0` for the active leaderboard.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/cycles/{cycleId}"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if include_hidden_users is not None:
            builder = builder.with_query_param(
                "includeHiddenUsers", include_hidden_users
            )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if previous_version is not None:
            builder = builder.with_query_param("previousVersion", previous_version)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetLeaderboardRankingResp.from_dict)

    async def reset_cycle(
        self,
        *,
        cycle_id: str,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes all user rankings for a leaderboard cycle

        Deletes all user rankings for the specified leaderboard cycle. Warning: This action permanently deletes all ranking data. Make sure to back up anything important before continuing.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEADERBOARD [DELETE]
        Required client scope: social

        Args:
            cycle_id: human readable unique code to identify cycles.
            leaderboard_code: Human-readable unique code identifying the leaderboard. Must be lowercase, up to 48 characters.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/cycles/{cycleId}/reset"
            )
            .with_bearer_token()
            .with_path_param("cycleId", cycle_id)
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reset(
        self,
        *,
        leaderboard_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes all user rankings for a leaderboard

        Deletes all user rankings for the specified leaderboard code. Warning: This action permanently deletes all ranking data. Make sure to back up anything important before continuing.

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
                + "/leaderboard/v3/admin/namespaces/{namespace}/leaderboards/{leaderboardCode}/reset"
            )
            .with_bearer_token()
            .with_path_param("leaderboardCode", leaderboard_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
