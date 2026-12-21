# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelBulkSaveNotificationSubscriptionV5Response,
    ApimodelBulkSubscribeV5Request,
    ApimodelGetNotificationSubscriberListV5Response,
    ApimodelGetNotificationSubscriberStatusV5Response,
    ApimodelSelfSubscribeNotificationV5Request,
    ApimodelSubscribeNotificationV5Request,
    ApimodelSubscribeNotificationV5Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminSubscriptionsResource:
    """Admin subscriptions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_subscribers(
        self,
        *,
        app: str,
        notification_type: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetNotificationSubscriberListV5Response]:
        """Get list of app notification subscribers (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SUBSCRIPTION [READ]&lt;/code&gt;

        Query param &#39;notificationType&#39; accepts: all, app-down, critical-vulnerability.

        Args:
            app: App Name
            namespace: Game namespace
            notification_type: Notification Type (all, app-down, critical-vulnerability)
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("notificationType", notification_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelGetNotificationSubscriberListV5Response.from_dict
        )

    async def update(
        self,
        *,
        app: str,
        body: ApimodelBulkSubscribeV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelBulkSaveNotificationSubscriptionV5Response]:
        """Bulk update of users subscribed to an app's notifications (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SUBSCRIPTION [UPDATE]&lt;/code&gt;

        Bulk update — each subscriber&#39;s notificationType map keys the change: true=subscribe, false=unsubscribe.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelBulkSaveNotificationSubscriptionV5Response.from_dict
        )

    async def add(
        self,
        *,
        app: str,
        body: ApimodelSubscribeNotificationV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSubscribeNotificationV5Response]:
        """Subscribe user(s) to an app notification (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SUBSCRIPTION [CREATE]&lt;/code&gt;

        Subscribe user(s) to an app notification. Each subscriber must
        provide exactly one of userId or emailAddress. Supported
        notificationType values: all, app-down, critical-vulnerability.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSubscribeNotificationV5Response.from_dict)

    async def delete(
        self,
        *,
        app: str,
        email_address: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Remove a user from the notification subscription by user ID or email address (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SUBSCRIPTION [DELETE]&lt;/code&gt;

        Remove a user from the notification subscription using either user ID
        or email address. Only one of them should be provided.

        Args:
            app: App Name
            namespace: Game namespace
            email_address: Email Address
            user_id: User ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if email_address is not None:
            builder = builder.with_query_param("emailAddress", email_address)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetNotificationSubscriberStatusV5Response]:
        """Get the caller's subscription status for the app (v5)

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SELF:SUBSCRIPTION [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions/me"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelGetNotificationSubscriberStatusV5Response.from_dict
        )

    async def add_my(
        self,
        *,
        app: str,
        body: ApimodelSelfSubscribeNotificationV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Subscribe the caller to an app notification (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SELF:SUBSCRIPTION [CREATE]&lt;/code&gt;

        Supported notificationType values: all, app-down, critical-vulnerability.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions/me"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_my(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unsubscribe the caller from all notifications for the app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP:ALERT:SELF:SUBSCRIPTION [DELETE]&lt;/code&gt;

        Removes all notification-type rows for the caller on this app.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/subscriptions/me"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
