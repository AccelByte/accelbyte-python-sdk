# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelBulkUsersFreeFormNotificationRequest,
    ModelCreateTemplateRequest,
    ModelCreateTopicRequest,
    ModelCreateTopicRequestV1,
    ModelFreeFormNotificationRequest,
    ModelFreeFormNotificationRequestV1,
    ModelGetAllNotificationTemplateSlugResp,
    ModelGetAllNotificationTopicsResponse,
    ModelLocalization,
    ModelNotificationResponse,
    ModelNotificationsResponse,
    ModelNotificationTemplateResponse,
    ModelNotificationTopicResponse,
    ModelNotificationTopicResponseV1,
    ModelNotificationWithTemplateRequest,
    ModelNotificationWithTemplateRequestV1,
    ModelTopicByNamespacesResponse,
    ModelUpdateTemplateRequest,
    ModelUpdateTopicRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class NotificationsResource:
    """Public notifications endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_my(
        self,
        *,
        end_time: int | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_time: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelNotificationResponse]:
        """Lists notifications for the current user

        Lists notifications in the current user's namespace. Use the `startTime` and `endTime` query parameters to filter by time range; both accept the `sequenceID` value (epoch timestamp) from a previous notification result. Supports offset/limit pagination via the `limit` and `offset` query parameters.

        Required permission: NAMESPACE:{namespace}:TOPIC [READ]

        Args:
            namespace: Game namespace
            end_time: Filter data until a certain end time (sequenceID) value in the notification
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_time: Filter data starting from a certain start time (sequenceID) value in the notification
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/notification/namespaces/{namespace}/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelNotificationResponse.from_dict)

    async def list_my_offline(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelNotificationsResponse]:
        """Lists offline notifications for the current user

        Get list of user's offline notifications in a namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/notification/offline/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelNotificationsResponse.from_dict)

    async def list_topics(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelTopicByNamespacesResponse]:
        """Lists notification topics in the namespace

        Get topic by namespace.

        Required permission: NAMESPACE:{namespace}:TOPIC [READ]

        Args:
            namespace: Game namespace
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelTopicByNamespacesResponse.from_dict)

    async def create_topic(
        self,
        *,
        body: ModelCreateTopicRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a new notification topic

        Creates a new notification topic. Topic names must consist of uppercase letters and underscores only (e.g., `TOPIC_TEST`). Creating a duplicate topic name is not allowed.

        Required permission: NAMESPACE:{namespace}:TOPIC [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_topic(
        self,
        *,
        topic: str,
        namespace: str | None = None,
    ) -> Result[ModelNotificationTopicResponse]:
        """Retrieves information about a notification topic

        Get topic information by topic name.

        Required permission: NAMESPACE:{namespace}:TOPIC [READ]

        Args:
            namespace: Game namespace
            topic: Topic name
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/topics/{topic}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelNotificationTopicResponse.from_dict)

    async def update_topic(
        self,
        *,
        topic: str,
        body: ModelUpdateTopicRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates information for a notification topic

        Updates information for the specified notification topic. Topic names must consist of uppercase letters and underscores only.

        Required permission: NAMESPACE:{namespace}:TOPIC [UPDATE]

        Args:
            namespace: Game namespace
            topic: Topic name
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/topics/{topic}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_topic(
        self,
        *,
        topic: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a notification topic

        Deletes the specified notification topic. Topic names must consist of uppercase letters and underscores only.

        Required permission: NAMESPACE:{namespace}:TOPIC [DELETE]

        Args:
            namespace: Game namespace
            topic: Topic name
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/topics/{topic}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send(
        self,
        *,
        user_id: str,
        body: ModelFreeFormNotificationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a freeform notification to a user

        Sends notification to a user.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/users/{userId}/freeform"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_templated(
        self,
        *,
        user_id: str,
        body: ModelNotificationWithTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a templated notification to a user

        Sends a notification to a user using a predefined template. Specify the template slug and language in the request. Use the context map to provide values for each template variable. Publish the template before use.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/users/{userId}/templated"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminNotificationsResource:
    """Admin notifications endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_send(
        self,
        *,
        body: ModelBulkUsersFreeFormNotificationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a freeform notification to a list of users

        Sends a freeform notification to a list of users in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/bulkUsers/freeform/notify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_active(
        self,
        *,
        body: ModelFreeFormNotificationRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a freeform notification to all connected users

        Sends a freeform notification to all currently connected users in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/freeform/notify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_templates(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelNotificationTemplateResponse]]:
        """Lists all notification templates in the namespace

        Lists all notification templates in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelNotificationTemplateResponse.from_dict(x) for x in d],
        )

    async def create_template(
        self,
        *,
        body: ModelCreateTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a new notification template

        Creates a new notification template. Use `{{key}}` placeholders in the template body for values to substitute when sending. A slug and language uniquely identify each template; creating a duplicate slug/language combination is not allowed.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_active_templated(
        self,
        *,
        body: ModelNotificationWithTemplateRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a templated notification to all connected users

        Sends a notification to all connected users using a predefined template. Specify the template slug and language in the request. Use the context map to provide values for each template variable defined in the template. Publish the template before use.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/notify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_template_localizations(
        self,
        *,
        template_slug: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetAllNotificationTemplateSlugResp]:
        """Lists all localisations for a notification template

        Lists all language localisations for the specified notification template.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
            template_slug: Identifier of the notification template to retrieve localisations for.
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateSlug", template_slug)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetAllNotificationTemplateSlugResp.from_dict)

    async def delete_template(
        self,
        *,
        template_slug: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a notification template and all its localisations

        Deletes the specified notification template and all associated language localisations.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [DELETE]

        Args:
            namespace: Game namespace
            template_slug: Identifier of the notification template to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateSlug", template_slug)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_template_localization(
        self,
        *,
        template_language: str,
        template_slug: str,
        namespace: str | None = None,
    ) -> Result[ModelLocalization]:
        """Retrieves a notification template localisation

        Retrieves the specified language localisation for a notification template.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
            template_language: Template language, follows IETF BCP 47 standard
            template_slug: Template slug. Accepts only alphabetical characters and hyphens.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLocalization.from_dict)

    async def update_template_localization(
        self,
        *,
        template_language: str,
        template_slug: str,
        body: ModelUpdateTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a notification template localisation

        Updates the specified language localisation for a notification template.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [UPDATE]

        Args:
            namespace: Game namespace
            template_language: Template language, follows IETF BCP 47 standard
            template_slug: Template slug. Accepts only alphabetical characters and hyphens.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_template_localization(
        self,
        *,
        template_language: str,
        template_slug: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a notification template localisation

        Deletes the specified language localisation from a notification template.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [DELETE]

        Args:
            namespace: Game namespace
            template_language: Template language, follows IETF BCP 47 standard
            template_slug: Template slug. Accepts only alphabetical characters and hyphens.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def publish_template_localization(
        self,
        *,
        template_language: str,
        template_slug: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Publishes a notification template localisation draft

        Publishes the notification template localisation draft. An empty draft will fail to publish.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
            template_language: Template language, follows IETF BCP 47 standard
            template_slug: Template slug. Accepts only alphabetical characters and hyphens.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}/publish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_topics(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetAllNotificationTopicsResponse]:
        """Lists notification topics in the namespace

        Lists notification topics in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetAllNotificationTopicsResponse.from_dict)

    async def create_topic(
        self,
        *,
        body: ModelCreateTopicRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a new notification topic

        Creates a new notification topic. Topic names must consist of uppercase letters and underscores only (e.g., `TOPIC_TEST`). Creating a duplicate topic name is not allowed.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/topics"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_topic(
        self,
        *,
        topic_name: str,
        namespace: str | None = None,
    ) -> Result[ModelNotificationTopicResponseV1]:
        """Retrieves information about a notification topic

        Retrieves information about the specified notification topic.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [READ]

        Args:
            namespace: Game namespace
            topic_name: Name of the notification topic to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/topics/{topicName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topicName", topic_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelNotificationTopicResponseV1.from_dict)

    async def update_topic(
        self,
        *,
        topic_name: str,
        body: ModelUpdateTopicRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates information for a notification topic

        Updates information for the specified notification topic. Topic names must consist of uppercase letters and underscores only.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [UPDATE]

        Args:
            namespace: Name of the notification topic to update.
            topic_name: Name of the topic to update. Must consist of uppercase letters and underscores only.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/topics/{topicName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topicName", topic_name)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_topic(
        self,
        *,
        topic_name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a notification topic

        Deletes the specified notification topic. Topic names must consist of uppercase letters and underscores only.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [DELETE]

        Args:
            namespace: Game namespace
            topic_name: Name of the notification topic to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/topics/{topicName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topicName", topic_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send(
        self,
        *,
        user_id: str,
        body: ModelFreeFormNotificationRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a freeform notification to a specific user

        Sends a freeform notification to the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/users/{userId}/freeform/notify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_templated(
        self,
        *,
        user_id: str,
        body: ModelNotificationWithTemplateRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a templated notification to a specific user

        Sends a notification to the specified user using a predefined template. Specify the template slug and language in the request. Use the context map to provide values for each template variable. Publish the template before use.

        Required permission: ADMIN:NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/lobby/v1/admin/notification/namespaces/{namespace}/users/{userId}/templates/notify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_connected(
        self,
        *,
        body: ModelFreeFormNotificationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a freeform notification to a user

        Sends notification to all connected users in a namespace.

        Required permission: NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/freeform"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_connected_templated(
        self,
        *,
        body: ModelNotificationWithTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a templated notification to a user

        Sends a notification to a user using a predefined template. Specify the template slug and language in the request. Use the context map to provide values for each template variable. Publish the template before use.

        Required permission: NAMESPACE:{namespace}:NOTIFICATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/templated"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_localized_template(
        self,
        *,
        template_language: str,
        template_slug: str,
        body: ModelUpdateTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a notification template draft

        Modifies the draft for the specified notification template localisation.

        Required permission: NAMESPACE:{namespace}:TEMPLATE [UPDATE]

        Args:
            namespace: Game namespace
            template_language: Language of the draft to update.
            template_slug: Identifier of the notification template.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def publish_template(
        self,
        *,
        template_language: str,
        template_slug: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Publishes a notification template draft

        Publishes the notification template localisation draft. An empty draft will fail to publish.

        Required permission: NAMESPACE:{namespace}:TEMPLATE [CREATE]

        Args:
            namespace: Game namespace
            template_language: Language of the draft to publish.
            template_slug: Identifier of the notification template.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/notification/namespaces/{namespace}/templates/{templateSlug}/languages/{templateLanguage}/publish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("templateLanguage", template_language)
            .with_path_param("templateSlug", template_slug)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
