# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreateSubscriptionRequest,
    ApimodelCreateSubscriptionResponse,
    ApimodelCreateTopicRequest,
    ApimodelListTopicsResponse,
    ApimodelTopicResponse,
    ApimodelTopicSubscription,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTopicsResource:
    """Admin topics endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def subscribe(
        self,
        *,
        app: str,
        body: ApimodelCreateSubscriptionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelCreateSubscriptionResponse]:
        """Subscribes the app to the specified async messaging topics

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:ASYNCMESSAGING:SUBSCRIPTIONS [CREATE]`

        Subscribe App queue to given Topic name list inside a game namespace.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/asyncmessaging/topics/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelCreateSubscriptionResponse.from_dict)

    async def unsubscribe(
        self,
        *,
        app: str,
        topic_name: str,
        namespace: str | None = None,
    ) -> Result[ApimodelTopicSubscription]:
        """Unsubscribes the app from an async messaging topic

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:ASYNCMESSAGING:SUBSCRIPTIONS [DELETE]`

        Unsubscribe App queue from a topic by Topic Name.

        Args:
            app: App Name
            namespace: Game namespace
            topic_name: Name of the topic to unsubscribe from.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/asyncmessaging/topics/{topicName}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topicName", topic_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelTopicSubscription.from_dict)

    async def list(
        self,
        *,
        fuzzy_topic_name: str | None = None,
        is_subscribed_by_app_name: str | None = None,
        is_unsubscribed_by_app_name: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelListTopicsResponse]:
        """Lists async messaging topics

        Lists all async messaging topics in the game namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:ASYNCMESSAGING:TOPICS [READ]

        Args:
            namespace: Game namespace
            fuzzy_topic_name: Fuzzy search for topic name
            is_subscribed_by_app_name: Filter to get only topics subscribed by given app name
            is_unsubscribed_by_app_name: Filter to get only topics unsubscribed by given app name
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/asyncmessaging/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if fuzzy_topic_name is not None:
            builder = builder.with_query_param("fuzzyTopicName", fuzzy_topic_name)
        if is_subscribed_by_app_name is not None:
            builder = builder.with_query_param(
                "isSubscribedByAppName", is_subscribed_by_app_name
            )
        if is_unsubscribed_by_app_name is not None:
            builder = builder.with_query_param(
                "isUnsubscribedByAppName", is_unsubscribed_by_app_name
            )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelListTopicsResponse.from_dict)

    async def create(
        self,
        *,
        body: ApimodelCreateTopicRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelTopicResponse]:
        """Creates an async messaging topic

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:ASYNCMESSAGING:TOPICS [CREATE]`

        Create New Async Messaging Topic, the topic name is unique inside a game namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/asyncmessaging/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelTopicResponse.from_dict)

    async def delete(
        self,
        *,
        topic_name: str,
        namespace: str | None = None,
    ) -> Result[ApimodelTopicResponse]:
        """Deletes an async messaging topic

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:ASYNCMESSAGING:TOPICS [DELETE]`

        Delete Async Messaging Topic inside a game namespace given its topic name.

        Args:
            namespace: Game namespace
            topic_name: Name of the topic to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/asyncmessaging/topics/{topicName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topicName", topic_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelTopicResponse.from_dict)
