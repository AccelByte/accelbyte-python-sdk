# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelClaimUserRewardsByGoalCodeRequest,
    ModelClaimUserRewardsReq,
    ModelClaimUsersRewardsRequest,
    ModelClaimUsersRewardsResponse,
    ModelEvaluatePlayerProgressionRequest,
    ModelFixStreakReq,
    ModelFixStreakResponse,
    ModelListFailedGrantsResponse,
    ModelListUserRewardsResponse,
    ModelRecoverCycleResponse,
    ModelRegrantRewardsReq,
    ModelRegrantRewardsResponse,
    ModelResolveFailedGrantsReq,
    ModelResolveFailedGrantsResponse,
    ModelStreakRestartResponse,
    ModelUserProgressionResponse,
    ModelUserReward,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ProgressResource:
    """Public progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def restore_my_cycle(
        self,
        *,
        challenge_code: str,
        cycle_start: str,
        namespace: str | None = None,
    ) -> Result[ModelRecoverCycleResponse]:
        """Recovers a missed cycle of the current user

        - Required permission: NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]
        The cost is read from the challenge config; the request has no body. Every reason a cycle cannot be recovered returns the same 422.

        Args:
            challenge_code: Unique code identifying the challenge.
            cycle_start: Start of the missed cycle (RFC 3339, UTC), as listed in the cycles of the progress response.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/challenges/{challengeCode}/cycles/{cycleStart}/recover"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("cycleStart", cycle_start)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRecoverCycleResponse.from_dict)

    async def claim_my_rewards_by_challenge_code(
        self,
        *,
        challenge_code: str,
        body: ModelClaimUserRewardsByGoalCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelUserReward]]:
        """Claims the current user's rewards by goal code

        Claims the current user's rewards from completed goals within a specific challenge.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/challenges/{challengeCode}/rewards/claim"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelUserReward.from_dict(x) for x in d])

    async def reset_my_streak(
        self,
        *,
        challenge_code: str,
        namespace: str | None = None,
    ) -> Result[ModelStreakRestartResponse]:
        """Starts the held streak of the current user over

        - Required permission: NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]
        The request has no body. A streak break that can still be recovered is held; this ends the hold as a new run whose Day 1 is the held cycle (recoveries already applied keep their rewards). Without a hold it returns 422.

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/challenges/{challengeCode}/streak-restart"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelStreakRestartResponse.from_dict)

    async def evaluate(
        self,
        *,
        challenge_code: list[str] | None = None,
        include_one_time_event: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Triggers progression evaluation for the current user

        Evaluates the current user's progressions for the specified challenges.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [UPDATE]

        Args:
            namespace: Game namespace
            challenge_code: Challenge codes to assess, supplied as a comma-separated list.
            include_one_time_event: Include one-time events (e.g. user achievement unlocks, platform linking). Normally this flag should be disabled and is only used to recover from failed one-time event processing.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/progress/evaluate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if challenge_code is not None:
            builder = builder.with_query_param("challengeCode", challenge_code)
        if include_one_time_event is not None:
            builder = builder.with_query_param(
                "includeOneTimeEvent", include_one_time_event
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my(
        self,
        *,
        challenge_code: str,
        date_time: str | None = None,
        goal_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserProgressionResponse]:
        """Lists the current user's goal progressions

        Lists the current user's goal progressions within a challenge. Supports filtering by goal code, date, and tags. Supports offset/limit pagination.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            date_time: Specific schedule date time. use RFC3339 format(2006-01-02T15:04:05Z).
            goal_code: Unique code of the goal to filter progressions by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tags: Filter goals by tags, comma separated value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/progress/{challengeCode}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if date_time is not None:
            builder = builder.with_query_param("dateTime", date_time)
        if goal_code is not None:
            builder = builder.with_query_param("goalCode", goal_code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserProgressionResponse.from_dict)

    async def list_past(
        self,
        *,
        challenge_code: str,
        index: int,
        goal_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserProgressionResponse]:
        """Lists the current user's progressions in a previous rotation

        Lists the current user's goal progressions from a previous rotation of the challenge. Supports offset/limit pagination.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            index: Rotation index. Treat rotation as an array sorted by the start time of a rotation in descending manner. positive integer. 0 indicates current or latest active rotation. increment the value to refer to specific past rotation.
            namespace: Game namespace
            goal_code: Unique code of the goal to filter progressions by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tags: Filter goals by tags, comma separated value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/progress/{challengeCode}/index/{index}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("index", index)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if goal_code is not None:
            builder = builder.with_query_param("goalCode", goal_code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserProgressionResponse.from_dict)

    async def list_my_rewards(
        self,
        *,
        challenge_code: str | None = None,
        goal_progression_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListUserRewardsResponse]:
        """Lists the current user's earned rewards

        Lists rewards earned by the current user, optionally filtered by challenge, goal progression, or status. Supports offset/limit pagination.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:REWARD [READ]

        Args:
            namespace: Game namespace
            challenge_code: Reward's challenge code
            goal_progression_id: Reward's goal progression id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 			default value: updatedAt:desc.
            status: User reward status
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if challenge_code is not None:
            builder = builder.with_query_param("challengeCode", challenge_code)
        if goal_progression_id is not None:
            builder = builder.with_query_param("goalProgressionId", goal_progression_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserRewardsResponse.from_dict)

    async def claim_my_rewards(
        self,
        *,
        body: ModelClaimUserRewardsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelUserReward]]:
        """Claims the current user's rewards

        Claims pending rewards for the current user from completed challenge goals.

        Required permission: NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/public/namespaces/{namespace}/users/me/rewards/claim"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelUserReward.from_dict(x) for x in d])


class AdminProgressResource:
    """Admin progress endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def evaluate(
        self,
        *,
        body: ModelEvaluatePlayerProgressionRequest | dict[str, Any],
        challenge_code: list[str] | None = None,
        include_one_time_event: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Triggers progression evaluation for users

        Evaluates progressions for up to 10 users in the specified challenges. Recalculates goal completion status based on current user statistics and activity.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [UPDATE]

        Args:
            namespace: Game namespace
            challenge_code: Challenge codes to assess, supplied as a comma-separated list.
            include_one_time_event: Include one-time events (e.g. user achievement unlocks, platform linking). Normally this flag should be disabled and is only used to recover from failed one-time event processing.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/progress/evaluate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if challenge_code is not None:
            builder = builder.with_query_param("challengeCode", challenge_code)
        if include_one_time_event is not None:
            builder = builder.with_query_param(
                "includeOneTimeEvent", include_one_time_event
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_failed_grants(
        self,
        *,
        ambiguous: bool | None = None,
        challenge_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListFailedGrantsResponse]:
        """Lists the rewards whose grant failed

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [READ]
        Lists the GRANT_FAILED rows of the namespace, oldest update first. A statistic grant that was sent and whose outcome is unknown is flagged ambiguous.

        Args:
            namespace: Game namespace
            ambiguous: true: only ambiguous statistic grants, false: only the others
            challenge_code: Only the rewards of this challenge
            limit: Number of results to return, 1 to 100 (a larger value returns 100); 0 is rejected
            offset: Number of results to skip for pagination
            user_id: Only the rewards of this user
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/rewards/failed-grants"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if ambiguous is not None:
            builder = builder.with_query_param("ambiguous", ambiguous)
        if challenge_code is not None:
            builder = builder.with_query_param("challengeCode", challenge_code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListFailedGrantsResponse.from_dict)

    async def claim_rewards_by_user_ids(
        self,
        *,
        body: list[ModelClaimUsersRewardsRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ModelClaimUsersRewardsResponse]]:
        """Claims rewards for a group of users

        Claims rewards for a group of users from their completed challenge goals.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/rewards/claim"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelClaimUsersRewardsResponse.from_dict(x) for x in d],
        )

    async def claim_rewards_by_challenge_code(
        self,
        *,
        challenge_code: str,
        user_id: str,
        body: ModelClaimUserRewardsByGoalCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelUserReward]]:
        """Claims rewards for a user by goal code

        Claims rewards for a single user from completed goals within a specific challenge.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/challenges/{challengeCode}/rewards/claim"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelUserReward.from_dict(x) for x in d])

    async def update_streak(
        self,
        *,
        challenge_code: str,
        user_id: str,
        body: ModelFixStreakReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelFixStreakResponse]:
        """Fixes the streak of a player

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [UPDATE]
        Support tool for a streak challenge: sets the player&#39;s streak (step) in the current run and the cycle of its latest step, and clears a held break. With grantRewards the corrected steps complete and pay (a step paid before is never paid again). Refused with 409 while a recovery of the player is in flight. Every call is audit logged with the admin, the states and the reason.

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/challenges/{challengeCode}/streak"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelFixStreakResponse.from_dict)

    async def list(
        self,
        *,
        challenge_code: str,
        user_id: str,
        date_time: str | None = None,
        goal_code: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserProgressionResponse]:
        """Lists a user's goal progressions

        Lists goal progressions for the specified user within a challenge. Supports filtering by goal code, date, and tags. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:PROGRESSION [READ]

        Args:
            challenge_code: Unique code identifying the challenge.
            namespace: Game namespace
            user_id: AccelByte user ID
            date_time: Specific schedule date time. use RFC3339 format(2006-01-02T15:04:05Z).
            goal_code: Unique code of the goal to filter progressions by.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tags: Filter goals by tags, comma separated value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/progress/{challengeCode}"
            )
            .with_bearer_token()
            .with_path_param("challengeCode", challenge_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if date_time is not None:
            builder = builder.with_query_param("dateTime", date_time)
        if goal_code is not None:
            builder = builder.with_query_param("goalCode", goal_code)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserProgressionResponse.from_dict)

    async def list_user_rewards(
        self,
        *,
        user_id: str,
        challenge_code: str | None = None,
        goal_progression_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelListUserRewardsResponse]:
        """Lists a user's earned rewards

        Lists rewards earned by the specified user, optionally filtered by challenge, goal progression, or status. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            challenge_code: Reward's challenge code
            goal_progression_id: Reward's goal progression id
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort list by attributes. 			default value: updatedAt:desc.
            status: User reward status
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/rewards"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if challenge_code is not None:
            builder = builder.with_query_param("challengeCode", challenge_code)
        if goal_progression_id is not None:
            builder = builder.with_query_param("goalProgressionId", goal_progression_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserRewardsResponse.from_dict)

    async def claim_rewards(
        self,
        *,
        user_id: str,
        body: ModelClaimUserRewardsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelUserReward]]:
        """Claims rewards for a user

        Claims pending rewards for the specified user from completed challenge goals.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/rewards/claim"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ModelUserReward.from_dict(x) for x in d])

    async def grant_failed_rewards(
        self,
        *,
        user_id: str,
        body: ModelRegrantRewardsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelRegrantRewardsResponse]:
        """Grants the failed rewards of a user again

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]
        Takes the row lease of each reward and runs the claim path. A statistic grant of unknown outcome needs confirmAmbiguous=true. Audit logged.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/rewards/regrant"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRegrantRewardsResponse.from_dict)

    async def cancel_failed_rewards(
        self,
        *,
        user_id: str,
        body: ModelResolveFailedGrantsReq | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelResolveFailedGrantsResponse]:
        """Resolves failed rewards of a user without granting them

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:REWARD [UPDATE]
        Sets each GRANT_FAILED reward to VOIDED: it is no longer owed, claimed, retried by the grant worker or listed, and is kept by its retention date. Nothing is granted. A reward whose grant is in flight is left as it is (GRANT_IN_PROGRESS); while a claim of the user runs the call is 409 and changes nothing. A grant that was already in flight and succeeds afterwards turns the reward into CLAIMED. In the progress cycle states the cycle of a voided reward counts as claimed. VOIDED is a new value of the reward status. Audit logged with the reason.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/users/{userId}/rewards/resolve"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelResolveFailedGrantsResponse.from_dict)
