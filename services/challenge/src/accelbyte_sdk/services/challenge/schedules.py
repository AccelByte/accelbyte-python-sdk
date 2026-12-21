# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelListScheduleByGoalResponse,
    ModelListSchedulesResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SchedulesResource:
    """Public schedules endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_by_goal(
        self,
        *,
        challenge_code: str,
        code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListScheduleByGoalResponse]:
        """Lists schedules for a goal

        Lists the schedules for a specific goal within a challenge for the current user. Supports offset/limit pagination.

        Args:
            challenge_code: Unique code identifying the challenge.
            code: Goal code
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}/schedules"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListScheduleByGoalResponse.from_dict)

    async def list(
        self,
        *,
        challenge_code: str,
        date_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListSchedulesResponse]:
        """Lists schedules for a challenge

        Lists the schedules for a challenge for the current user. Use the `dateTime` parameter to retrieve schedules before a given time. Supports offset/limit pagination.

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            date_time: Use RFC3339 format(2006-01-02T15:04:05Z).
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/challenges/{challengeCode}/schedules"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if date_time is not None:
            builder = builder.with_query_param("dateTime", date_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListSchedulesResponse.from_dict)


class AdminSchedulesResource:
    """Admin schedules endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_by_goal(
        self,
        *,
        challenge_code: str,
        code: str,
        limit: int | None = None,
        offset: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListScheduleByGoalResponse]:
        """Lists schedules for a goal

        Lists the schedules for a specific goal within a challenge, optionally filtered by user. Supports offset/limit pagination.

        Args:
            challenge_code: Unique code identifying the challenge.
            code: Goal code
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}/schedules"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListScheduleByGoalResponse.from_dict)

    async def list(
        self,
        *,
        challenge_code: str,
        date_time: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListSchedulesResponse]:
        """Lists schedules for a challenge

        Lists the schedules for a challenge, optionally filtered by user and by a date cutoff. Use the `dateTime` parameter to retrieve schedules before a given time. Supports offset/limit pagination.

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            date_time: Use RFC3339 format(2006-01-02T15:04:05Z).
            limit: Number of results to return
            offset: Number of results to skip for pagination
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/schedules"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if date_time is not None:
            builder = builder.with_query_param("dateTime", date_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListSchedulesResponse.from_dict)
