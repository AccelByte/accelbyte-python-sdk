# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ClientmodelListClientPermissionSet,
    ClientmodelListTemplatesResponse,
    ClientmodelListUpsertModulesRequest,
    ClientmodelPermissionSetDeleteGroupRequest,
    ClientmodelUpsertPermissionModulePackageRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminClientConfigResource:
    """Admin client-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_permissions(
        self,
        *,
        exclude_permissions: bool | None = None,
    ) -> Result[ClientmodelListClientPermissionSet]:
        """Lists available client configuration permissions

        List Client available permissions

        Args:
            exclude_permissions: If exclude permissions
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/clientConfig/permissions")
            .with_bearer_token()
        )
        if exclude_permissions is not None:
            builder = builder.with_query_param(
                "excludePermissions", exclude_permissions
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelListClientPermissionSet.from_dict)

    async def upsert_permissions(
        self,
        *,
        body: ClientmodelListUpsertModulesRequest | dict[str, Any],
        force_delete: bool | None = None,
    ) -> Result[None]:
        """Updates or creates client permission modules

        Update Client available permissions, if module or group not exists, it will auto create.

        Required permission: ADMIN:CLIENTCONFIG [UPDATE]

        Args:
            force_delete: Forces update even when deletions affect groups or modules currently assigned to a client. When false, the request fails if any deletion target is in use.
        """
        builder = (
            self._sdk.raw()
            .put(self._sdk.config.base_url() + "/iam/v3/admin/clientConfig/permissions")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if force_delete is not None:
            builder = builder.with_query_param("forceDelete", force_delete)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_permission(
        self,
        *,
        body: ClientmodelPermissionSetDeleteGroupRequest | dict[str, Any],
        force_delete: bool | None = None,
    ) -> Result[None]:
        """Deletes client configuration permissions by module and group

        Delete Client config permissions by module and group.

        Required permission: ADMIN:CLIENTCONFIG [DELETE]

        Args:
            force_delete: Forces deletion even if the target group or module is currently assigned to a client. When false, the request fails if the group or module is in use.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/iam/v3/admin/clientConfig/permissions"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        if force_delete is not None:
            builder = builder.with_query_param("forceDelete", force_delete)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_module_package(
        self,
        *,
        body: ClientmodelUpsertPermissionModulePackageRequest | dict[str, Any],
    ) -> Result[None]:
        """Set permission module package info

        Sets the package info for a permission module. Ignores the module if it is not found.

        Required permission: ADMIN:CLIENTCONFIG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/clientConfig/permissions/package"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_templates(self) -> Result[ClientmodelListTemplatesResponse]:
        """Lists available client configuration templates

        List client templates
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/clientConfig/templates")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelListTemplatesResponse.from_dict)
