# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIListRuleSetsResponse,
    APIRuleSetPayload,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRuleSetsResource:
    """Admin rule-sets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[APIListRuleSetsResponse]:
        """Lists rule sets in the namespace

        Lists rule sets registered in the namespace. Pagination is offset-based using the limit and offset query parameters.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:RULES [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Rule Set name
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/rulesets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIListRuleSetsResponse.from_dict)

    async def create(
        self,
        *,
        body: APIRuleSetPayload | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a match rule set

        Creates a new rule set.

        A rule set has a name and contains arbitrary data meaningful to one or more match functions. A match pool uses the name to select the rule set data to send to the match function when matchmaking in that pool.

        To use a custom rule set, set enable_custom_match_function=true. Default: false.

        When enable_custom_match_function=true, the rule set only checks whether the rule is valid JSON.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:RULES [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/rulesets"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        ruleset: str,
        namespace: str | None = None,
    ) -> Result[APIRuleSetPayload]:
        """Retrieves details for a rule set

        Returns the configuration and details for the specified rule set.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:RULES [READ]

        Args:
            namespace: Game namespace
            ruleset: Name of the rule set
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/rulesets/{ruleset}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleset", ruleset)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIRuleSetPayload.from_dict)

    async def update(
        self,
        *,
        ruleset: str,
        body: APIRuleSetPayload | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIRuleSetPayload]:
        """Updates a match rule set

        Updates an existing matchmaking rule set.

        To use a custom rule set, set enable_custom_match_function=true. Default: false.

        When enable_custom_match_function=true, the rule set only checks whether the rule is valid JSON.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:RULES [UPDATE]

        Args:
            namespace: Game namespace
            ruleset: Name of the match rule set
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/rulesets/{ruleset}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleset", ruleset)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIRuleSetPayload.from_dict)

    async def delete(
        self,
        *,
        ruleset: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a rule set

        Deletes an existing rule set.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:RULES [DELETE]

        Args:
            namespace: Game namespace
            ruleset: Name of the rule set
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/rulesets/{ruleset}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("ruleset", ruleset)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
