# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RestapiModerationRuleActiveRequest,
    RestapiModerationRuleRequest,
    RestapiModerationRuleResponse,
    RestapiModerationRulesList,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRulesResource:
    """Admin rules endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: RestapiModerationRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates an auto moderation rule

        Creates an auto moderation rule for the namespace. Supported categories: UGC, USER, CHAT, EXTENSION. Supported actions: `hideContent` (hides the content), banAccount (bans the user account), deleteChat (deletes the chat). The action field (deprecated) — use the actions field instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rule"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        rule_id: str,
        body: RestapiModerationRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiModerationRuleResponse]:
        """Updates an auto moderation rule

        Updates an auto moderation rule for the namespace. Supported categories: UGC, USER, CHAT, EXTENSION. Supported actions: `hideContent` (hides the content), banAccount (bans the user account), deleteChat (deletes the chat). The action field (deprecated) — use the actions field instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [UPDATE]

        Args:
            namespace: Game namespace
            rule_id: Auto moderation rule ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rule/{ruleId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleId", rule_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiModerationRuleResponse.from_dict)

    async def delete(
        self,
        *,
        rule_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an auto moderation rule

        Deletes the auto moderation rule with the specified ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [DELETE]

        Args:
            namespace: Game namespace
            rule_id: Auto moderation rule ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rule/{ruleId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleId", rule_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_status(
        self,
        *,
        rule_id: str,
        body: RestapiModerationRuleActiveRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Enables or disables an auto moderation rule

        Enables or disables the auto moderation rule with the specified ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [UPDATE]

        Args:
            namespace: Game namespace
            rule_id: Auto moderation rule ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rule/{ruleId}/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleId", rule_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        category: str | None = None,
        extension_category: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiModerationRulesList]:
        """Lists auto moderation rules for a namespace

        Lists auto moderation rules for a namespace with offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [READ]

        Args:
            namespace: Game namespace
            category: Filter rules by category
            extension_category: Filter rules by extension category
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rules"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        if extension_category is not None:
            builder = builder.with_query_param("extensionCategory", extension_category)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiModerationRulesList.from_dict)

    async def get(
        self,
        *,
        rule_id: str,
        namespace: str | None = None,
    ) -> Result[RestapiModerationRuleResponse]:
        """Retrieves an auto moderation rule

        Retrieves the auto moderation rule with the specified ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:RULE [READ]

        Args:
            namespace: Game namespace
            rule_id: Auto moderation rule ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/rules/{ruleId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleId", rule_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiModerationRuleResponse.from_dict)
