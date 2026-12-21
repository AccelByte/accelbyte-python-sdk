# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsGetGroupListRequest,
    ModelsGetGroupsListResponse,
    ModelsGetGroupsResponse,
    ModelsGroupResponse,
    ModelsPublicCreateNewGroupRequest,
    ModelsUpdateGroupCustomAttributesRequest,
    ModelsUpdateGroupCustomRuleRequest,
    ModelsUpdateGroupPredefinedRuleRequest,
    ModelsUpdateGroupRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GroupsResource:
    """Public groups endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        group_name: str | None = None,
        group_region: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupsListResponse]:
        """Lists public and open groups

        Lists OPEN and PUBLIC groups in the namespace. Supports filtering by group name and region. Use the limit and offset parameters to paginate results.

        Required client scope: social

        Args:
            namespace: Game namespace
            group_name: Query Group Name
            group_region: Query Group Region
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if group_name is not None:
            builder = builder.with_query_param("groupName", group_name)
        if group_region is not None:
            builder = builder.with_query_param("groupRegion", group_region)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupsListResponse.from_dict)

    async def create_v1(
        self,
        *,
        body: ModelsPublicCreateNewGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Creates a new group

        Specify **groupName** and **groupRegion** (required). Optionally include **groupDescription**, **groupIcon**, and **customAttributes**.

        Group rules (**groupRules**) can define custom rules and predefined rules scoped to this group:

        *   **allowedAction**: available actions — joinGroup or createGroup
        *   **ruleAttribute**: player attribute to check
        *   **ruleCriteria**: comparison type — EQUAL, MINIMUM, or MAXIMUM
        *   **ruleValue**: value to compare against

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "create_v1 is deprecated: use create() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Retrieves group information

        By its ID.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def set_v1(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Replaces an existing group

        Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to replace.
            namespace: Game namespace
        """
        warnings.warn(
            "set_v1 is deprecated: use set() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def delete_v1(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a group

        Requires the GROUP [DELETE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to delete.
            namespace: Game namespace
        """
        warnings.warn(
            "delete_v1 is deprecated: use delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_v1(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates an existing group

        Supports partial updates — only the provided fields change. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to update.
            namespace: Game namespace
        """
        warnings.warn(
            "update_v1 is deprecated: use update() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_custom_attributes_v1(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupCustomAttributesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Replaces custom attributes for a group

        Replaces all custom attributes for a group. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        warnings.warn(
            "update_custom_attributes_v1 is deprecated: use update_custom_attributes() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/attributes/custom"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_custom_rule_v1(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupCustomRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates custom rules for a group

        Updates the custom rules for a group. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        warnings.warn(
            "update_custom_rule_v1 is deprecated: use update_custom_rule() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/rules/custom"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_predefined_rule_v1(
        self,
        *,
        allowed_action: str,
        group_id: str,
        body: ModelsUpdateGroupPredefinedRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates a predefined rule in a group

        For the specified allowed action. If the group does not yet define the action, the operation adds it. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            allowed_action: Allowed action, any available action in service
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        warnings.warn(
            "update_predefined_rule_v1 is deprecated: use update_predefined_rule() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/rules/defined/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def delete_predefined_rule_v1(
        self,
        *,
        allowed_action: str,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a predefined rule from a group

        Based on the allowed action. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            allowed_action: Allowed action, any available action in service
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        warnings.warn(
            "delete_predefined_rule_v1 is deprecated: use delete_predefined_rule() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/public/namespaces/{namespace}/groups/{groupId}/rules/defined/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def create(
        self,
        *,
        body: ModelsPublicCreateNewGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Creates a new group

        Required fields: **groupName** and **groupRegion**. Optional fields: **groupDescription**, **groupIcon**, and **customAttributes**.

        Group rules (**groupRules**) can define custom rules and predefined rules scoped to this group:

        *   **allowedAction**: available actions — joinGroup or inviteGroup
        *   **ruleAttribute**: player attribute to check
        *   **ruleCriteria**: comparison type — EQUAL, MINIMUM, or MAXIMUM
        *   **ruleValue**: value to compare against

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelsGetGroupListRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupsResponse]:
        """Retrieves groups by IDs

        Retrieves a list of groups by their IDs.

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupsResponse.from_dict)

    async def set(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Replaces an existing group

        Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to replace.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def delete(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a group

        Requires the GROUP [DELETE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates an existing group

        Supports partial updates — only provided fields take effect. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_custom_attributes(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupCustomAttributesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Replaces custom attributes for a group

        Replaces all custom attributes for a group. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/attributes/custom"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_custom_rule(
        self,
        *,
        group_id: str,
        body: ModelsUpdateGroupCustomRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates custom rules for a group

        Updates the custom rules for a group. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/rules/custom"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def update_predefined_rule(
        self,
        *,
        allowed_action: str,
        group_id: str,
        body: ModelsUpdateGroupPredefinedRuleRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Updates a predefined rule in a group

        For the specified allowed action. If the action is not yet defined in the group, the operation adds it. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            allowed_action: Allowed action, any available action in service
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/rules/defined/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def delete_predefined_rule(
        self,
        *,
        allowed_action: str,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a predefined rule from a group

        Based on the allowed action. Requires the GROUP [UPDATE] member role permission. Verifies that the requesting user belongs to the specified group.

        Required client scope: social

        Args:
            allowed_action: Allowed action, any available action in service
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v2/public/namespaces/{namespace}/groups/{groupId}/rules/defined/{allowedAction}"
            )
            .with_bearer_token()
            .with_path_param("allowedAction", allowed_action)
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminGroupsResource:
    """Admin groups endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        configuration_code: str | None = None,
        group_name: str | None = None,
        group_region: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupsListResponse]:
        """Lists groups in a namespace

        Lists all groups in the namespace across all configuration types. Supports filtering by configuration code, group name, and region. Use the limit and offset parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            configuration_code: Query Group Configuration Code
            group_name: Query Group Name
            group_region: Query Group Region
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if configuration_code is not None:
            builder = builder.with_query_param("configurationCode", configuration_code)
        if group_name is not None:
            builder = builder.with_query_param("groupName", group_name)
        if group_region is not None:
            builder = builder.with_query_param("groupRegion", group_region)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupsListResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGroupResponse]:
        """Retrieves a group by ID

        Retrieves group information by its ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP [READ]
        Required client scope: social

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGroupResponse.from_dict)

    async def delete(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an existing group

        Deletes a group by its ID. Returns 404 if the group does not exist.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP:{groupId} [DELETE]
        Required client scope: social

        Args:
            group_id: Unique identifier for the group to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/group/v1/admin/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_get(
        self,
        *,
        body: ModelsGetGroupListRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGetGroupsResponse]:
        """Retrieves groups by IDs

        Retrieves a list of groups by their IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:GROUP [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/group/v2/admin/namespaces/{namespace}/groups/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetGroupsResponse.from_dict)
