# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAddInboxCategoryRequest,
    ModelsAddInboxCategoryResponse,
    ModelsGetInboxCategoriesResponseItem,
    ModelsGetInboxMessagesResponse,
    ModelsGetInboxStatsResponse,
    ModelsGetInboxUsersResponse,
    ModelsGetListTopicKafkaResponse,
    ModelsJSONSchemaType,
    ModelsSaveInboxMessageRequest,
    ModelsSaveInboxMessageResponse,
    ModelsSendInboxMessageRequest,
    ModelsSendInboxMessageResponse,
    ModelsUnsendInboxMessageRequest,
    ModelsUnsendInboxMessageResponse,
    ModelsUpdateInboxCategoryRequest,
    ModelsUpdateInboxMessageRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminInboxResource:
    """Admin inbox endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_categories(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelsGetInboxCategoriesResponseItem]]:
        """Retrieves inbox categories for a namespace

        Returns all inbox message categories configured for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/categories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsGetInboxCategoriesResponseItem.from_dict(x) for x in d],
        )

    async def create_category(
        self,
        *,
        body: ModelsAddInboxCategoryRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAddInboxCategoryResponse]:
        """Adds an inbox category

        Add inbox category.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/categories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAddInboxCategoryResponse.from_dict)

    async def delete_category(
        self,
        *,
        category: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an inbox category

        Permanently removes the specified inbox category from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [DELETE]

        Args:
            category: Name of the category to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/categories/{category}"
            )
            .with_bearer_token()
            .with_path_param("category", category)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_category(
        self,
        *,
        category: str,
        body: ModelsUpdateInboxCategoryRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates an inbox category

        Update inbox category

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [UPDATE]

        Args:
            category: Name of the category to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/categories/{category}"
            )
            .with_bearer_token()
            .with_path_param("category", category)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_category_schema(
        self,
        *,
        category: str,
        namespace: str | None = None,
    ) -> Result[ModelsJSONSchemaType]:
        """Retrieves the schema for an inbox category

        Get category schema.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [READ]

        Args:
            category: Name of the category.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/categories/{category}/schema.json"
            )
            .with_bearer_token()
            .with_path_param("category", category)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsJSONSchemaType.from_dict)

    async def list_kafka_topics(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsGetListTopicKafkaResponse]:
        """Lists Kafka topics for inbox notifications

        Get list kafka topic. example result chat,sessionNotification

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:CATEGORY [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/list/topic/kafka"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetListTopicKafkaResponse.from_dict)

    async def delete_message(
        self,
        *,
        message_id: str,
        force: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an inbox message

        Delete inbox message

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [DELETE]

        Args:
            message_id: Unique identifier of the inbox message.
            namespace: Game namespace
            force: Only for testing purposes, to force delete data
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/message/{messageId}"
            )
            .with_bearer_token()
            .with_path_param("messageId", message_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if force is not None:
            builder = builder.with_query_param("force", force)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_messages(
        self,
        *,
        active_only: bool | None = None,
        end_created_at: int | None = None,
        limit: int | None = None,
        message_id: list[str] | None = None,
        offset: int | None = None,
        order: str | None = None,
        scope: str | None = None,
        start_created_at: int | None = None,
        status: str | None = None,
        transient: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetInboxMessagesResponse]:
        """Lists inbox messages for a namespace

        Lists inbox messages for a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [READ]

        Args:
            namespace: Game namespace
            active_only: When true, returns only active messages.
            end_created_at: Upper bound for the message creation timestamp (Unix epoch).
            limit: Number of results to return
            message_id: Filters results to the specified message IDs.
            offset: Number of results to skip for pagination
            order: Sort order for results. Valid values: createdAt:asc, createdAt:desc.
            scope: Message scope
            start_created_at: Lower bound for the message creation timestamp (Unix epoch).
            status: Message status
            transient: Transient message filter
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if end_created_at is not None:
            builder = builder.with_query_param("endCreatedAt", end_created_at)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if message_id is not None:
            for item in message_id:
                builder = builder.with_query_param("messageId", item)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if scope is not None:
            builder = builder.with_query_param("scope", scope)
        if start_created_at is not None:
            builder = builder.with_query_param("startCreatedAt", start_created_at)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if transient is not None:
            builder = builder.with_query_param("transient", transient)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetInboxMessagesResponse.from_dict)

    async def create_message(
        self,
        *,
        body: ModelsSaveInboxMessageRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsSaveInboxMessageResponse]:
        """Creates an inbox message

        Save inbox message

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsSaveInboxMessageResponse.from_dict)

    async def unsend_message(
        self,
        *,
        inbox: str,
        body: ModelsUnsendInboxMessageRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUnsendInboxMessageResponse]:
        """Retracts an inbox message from specified recipients

        Unsend inbox message

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [UPDATE]

        Args:
            inbox: Message
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages/{inbox}/unsend"
            )
            .with_bearer_token()
            .with_path_param("inbox", inbox)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUnsendInboxMessageResponse.from_dict)

    async def list_users(
        self,
        *,
        inbox: str,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetInboxUsersResponse]:
        """Lists users who received an inbox message

        Lists users who received an inbox message. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [READ]

        Args:
            inbox: Message id
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Message status
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages/{inbox}/users"
            )
            .with_bearer_token()
            .with_path_param("inbox", inbox)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetInboxUsersResponse.from_dict)

    async def update_message(
        self,
        *,
        message_id: str,
        body: ModelsUpdateInboxMessageRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates an inbox message

        Update inbox message

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [UPDATE]

        Args:
            message_id: Unique identifier of the inbox message.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages/{messageId}"
            )
            .with_bearer_token()
            .with_path_param("messageId", message_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_message(
        self,
        *,
        message_id: str,
        body: ModelsSendInboxMessageRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsSendInboxMessageResponse]:
        """Sends an inbox message to its recipients

        Send inbox message

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [UPDATE]

        Args:
            message_id: Unique identifier of the inbox message to send.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/messages/{messageId}/send"
            )
            .with_bearer_token()
            .with_path_param("messageId", message_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsSendInboxMessageResponse.from_dict)

    async def list_stats(
        self,
        *,
        message_id: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetInboxStatsResponse]:
        """Retrieves inbox statistics for specified messages

        Get inbox stats

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:INBOX [READ]

        Args:
            namespace: Game namespace
            message_id: Filters stats to the specified message IDs.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/inbox/namespaces/{namespace}/stats"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if message_id is not None:
            for item in message_id:
                builder = builder.with_query_param("messageId", item)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetInboxStatsResponse.from_dict)
