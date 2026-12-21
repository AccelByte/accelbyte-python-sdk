# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelChallengeResponse,
    ModelCreateChallengeRequest,
    ModelGetSlotsResponse,
    ModelListChallengeResponse,
    ModelListPeriodsResponse,
    ModelSchedule,
    ModelUpdateChallengeRequest,
    ModelUpdateChallengeScheduleRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ChallengesResource:
    """Public challenges endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        keyword: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListChallengeResponse]:
        """Lists challenges in the namespace

        Lists challenges available in the namespace. Supports filtering by code keyword, status, and tags. Supports offset/limit pagination.

        Required permission: NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            namespace: Game namespace
            keyword: Filter challenges by code with likes behavior
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 			default value: updatedAt:desc.
            status: Challenge status
            tags: Filter challenges by tags, comma separated value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/challenges"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if keyword is not None:
            builder = builder.with_query_param("keyword", keyword)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListChallengeResponse.from_dict)


class AdminChallengesResource:
    """Admin challenges endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        keyword: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListChallengeResponse]:
        """Lists challenges in the namespace

        Lists available challenges in the namespace, optionally filtered by code keyword, status, or tags. Supports cursor-based pagination via the `paging` field.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            namespace: Game namespace
            keyword: Filter challenges by code with likes behavior
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 			default value: updatedAt:desc.
            status: Challenge status
            tags: Filter challenges by tags, comma separated value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if keyword is not None:
            builder = builder.with_query_param("keyword", keyword)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListChallengeResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelCreateChallengeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelChallengeResponse]:
        """Creates a new challenge

        Creates a new challenge in the namespace. A challenge is a collection of goals that players can complete on a configurable schedule.

        The code must use only lowercase letters, numbers, and hyphens, starting and ending with a letter. Rotation (DAILY, WEEKLY, MONTHLY, NONE) controls how often the active goal set changes. Assignment rule (FIXED, RANDOMIZED, UNSCHEDULED, CUSTOM) controls how the challenge distributes goals to users. To configure a challenge that never ends, omit both `endDate` and `endAfter`.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelChallengeResponse.from_dict)

    async def list_active(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListChallengeResponse]:
        """Lists a user's active challenges

        Lists the active challenges in which the specified user is currently participating. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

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
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/users/{userId}"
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
        return parse(response.ok, ModelListChallengeResponse.from_dict)

    async def get(
        self,
        *,
        challenge_code: str,
        namespace: str | None = None,
    ) -> Result[ModelChallengeResponse]:
        """Retrieves a challenge by code

        Retrieves the details of the specified challenge by its code.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            challenge_code: The code of the challenge data to get
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelChallengeResponse.from_dict)

    async def update(
        self,
        *,
        challenge_code: str,
        body: ModelUpdateChallengeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelChallengeResponse]:
        """Updates a challenge

        Updates the configuration of an existing challenge. Modifiable fields include name, description, schedule dates, rotation, assignment rule, goal visibility, reset configuration, and tags. The challenge code is immutable.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [UPDATE]

        Args:
            challenge_code: The code of the challenge data to update
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelChallengeResponse.from_dict)

    async def delete(
        self,
        *,
        challenge_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a challenge

        Deletes the specified challenge and all its associated goals and schedules.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [DELETE]

        Args:
            challenge_code: Unique code identifying the challenge to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_periods(
        self,
        *,
        challenge_code: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListPeriodsResponse]:
        """Lists rotation periods of a challenge

        Lists the rotation periods for the specified challenge. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/periods"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListPeriodsResponse.from_dict)

    async def randomize(
        self,
        *,
        challenge_code: str,
        namespace: str | None = None,
    ) -> Result[list[ModelSchedule]]:
        """Triggers goal randomization for a challenge

        Executes a randomized goal schedule assignment for a challenge that uses the RANDOMIZED assignment rule with `randomizedPerRotation` set to true.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [UPDATE]

        Args:
            challenge_code: Unique code identifying the challenge to randomize.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/randomize"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelSchedule.from_dict(x) for x in d])

    async def get_slots(
        self,
        *,
        challenge_code: str,
        namespace: str | None = None,
    ) -> Result[ModelGetSlotsResponse]:
        """Get Challenge Slots

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]
        Returns the slot configuration for a FIXED or RANDOMIZED (non-per-rotation) assignment challenge.
        For repeating challenges (repeatAfter set), the response contains two separate fields:
          - templateSlots: the authoritative future configuration from TemplateSlots (goals only, no timing).
          - currentRound: the actual running state of the current (or nearest) round (goals + startTime/endTime from schedule documents).
        These two may differ when a slot move was deferred because the target slot was active.
        For non-repeating challenges, only currentRound is returned (templateSlots is absent).

        Args:
            challenge_code: challenge code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/slots"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetSlotsResponse.from_dict)

    async def delete_tied(
        self,
        *,
        challenge_code: str,
        safe_delete: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a tied challenge and all related data

        Deletes a TIED challenge along with all related data, including goals, schedules, and player progressions.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [DELETE]

        Args:
            challenge_code: Unique code identifying the tied challenge to delete.
            namespace: Game namespace
            safe_delete: Since the early goal progress data does not include the namespace, it may lead to accidental deletion. If you want to safely delete this data, please set it to true, and it will check whether have conflict data.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/tied"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if safe_delete is not None:
            builder = builder.with_query_param("safeDelete", safe_delete)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_tied_schedule(
        self,
        *,
        challenge_code: str,
        body: ModelUpdateChallengeScheduleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelChallengeResponse]:
        """Updates the schedule of a tied challenge

        Updates the schedule for a TIED challenge. Supported actions are STOP (retires the challenge) and `ACCELERATE` (advances the end time; not applicable to challenges with `endAfter` set).

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [UPDATE]

        Args:
            challenge_code: Unique code identifying the tied challenge to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/tied/schedule"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelChallengeResponse.from_dict)
