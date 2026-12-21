# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelCreateGoalRequest,
    ModelGetGoalsResponse,
    ModelGoalResponse,
    ModelMoveGoalToSlotRequest,
    ModelUpdateGoalRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GoalsResource:
    """Public goals endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        challenge_code: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetGoalsResponse]:
        """Lists goals of a challenge

        Lists the goals defined within the specified challenge. Supports offset/limit pagination.

        Required permission: NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 				default value: updatedAt:desc.
            tags: Filter list by tags
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/challenges/{challengeCode}/goals"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetGoalsResponse.from_dict)


class AdminGoalsResource:
    """Admin goals endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        challenge_code: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetGoalsResponse]:
        """Lists goals of a challenge

        Lists the goals defined within the specified challenge. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 			default value: updatedAt:desc.
            tags: Filter list by tags
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetGoalsResponse.from_dict)

    async def create(
        self,
        *,
        challenge_code: str,
        body: ModelCreateGoalRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelGoalResponse]:
        """Creates a new goal

        Creates a new goal within the specified challenge. Goals define a set of completion criteria players must meet to earn rewards. Each group contains predicates that track player progression by statistic, achievement, account event, or entitlement; groups within a goal use OR logic. A challenge supports up to 100 goals. Adding a goal to a TIED challenge may affect existing user progress.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [CREATE]

        Args:
            challenge_code: Unique code identifying the challenge to add the goal to.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGoalResponse.from_dict)

    async def get(
        self,
        *,
        challenge_code: str,
        code: str,
        namespace: str | None = None,
    ) -> Result[ModelGoalResponse]:
        """Retrieves a goal

        Retrieves the details of a specific goal within a challenge.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            code: Goal code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGoalResponse.from_dict)

    async def update(
        self,
        *,
        challenge_code: str,
        code: str,
        body: ModelUpdateGoalRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelGoalResponse]:
        """Updates a goal

        Updates the configuration of an existing goal within a challenge. Modifiable fields include name, description, schedule, criteria groups, rewards, tags, and active status.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [UPDATE]

        Args:
            challenge_code: Unique code identifying the challenge.
            code: Goal code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGoalResponse.from_dict)

    async def delete(
        self,
        *,
        challenge_code: str,
        code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a goal

        Deletes the specified goal from the challenge. Deleting a goal from a TIED challenge may affect or delete existing user progress data, which takes effect at the next evaluation cycle.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [DELETE]

        Args:
            challenge_code: Unique code identifying the challenge.
            code: Goal code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def move_to_slot(
        self,
        *,
        challenge_code: str,
        code: str,
        body: ModelMoveGoalToSlotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Move Goal to Another Slot

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [UPDATE]
        Moves a goal to a target slot in a FIXED or non-per-rotation RANDOMIZED challenge with repeatAfter set.
        slotIndex is 0-based and must be in [0, repeatAfter-1].
        Pass slotIndex = -1 to remove the goal from all slots; it will no longer appear in future rounds.
        TemplateSlots and all non-finished schedule documents are updated immediately.
        The currently active schedule document for the affected slot is skipped to avoid
        disrupting in-progress user progressions; the change takes effect from the next round.
        Finished (past) schedule documents are never modified.

        Args:
            challenge_code: challenge code
            code: goal code
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/{challengeCode}/goals/{code}/slots"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("code", code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
