# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelGetListOfAppConfigsV5Response,
    ApimodelSaveAppConfigV5Request,
    ApimodelSaveAppConfigV5Response,
    ApimodelSaveSecretV5Request,
    ApimodelUpdateAppConfigV5Request,
    ApimodelUpdateAppConfigV5Response,
    ApimodelUpdateSecretV5Request,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_secrets(
        self,
        *,
        app: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelGetListOfAppConfigsV5Response]:
        """Get list of environment secrets (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECRET [READ]&lt;/code&gt;

        Get list of environment secrets per app.

        Args:
            app: App Name
            namespace: Game namespace
            limit: Limit
            offset: Offset
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/secrets"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetListOfAppConfigsV5Response.from_dict)

    async def create_secret(
        self,
        *,
        app: str,
        body: ApimodelSaveSecretV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSaveAppConfigV5Response]:
        """Save an environment secret (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECRET [CREATE]&lt;/code&gt;

        Save an environment secret. Secret will always be masked.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/secrets"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSaveAppConfigV5Response.from_dict)

    async def update_secret(
        self,
        *,
        app: str,
        config_id: str,
        body: ApimodelUpdateSecretV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelUpdateAppConfigV5Response]:
        """Update an environment secret (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECRET [UPDATE]&lt;/code&gt;

        Update an environment secret. Secret will always be masked.

        Args:
            app: App Name
            config_id: Config ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/secrets/{configId}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("configId", config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelUpdateAppConfigV5Response.from_dict)

    async def delete_secret(
        self,
        *,
        app: str,
        config_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Delete an environment secret (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECRET [DELETE]&lt;/code&gt;

        Delete an environment secret by its config id.

        Args:
            app: App Name
            config_id: Config ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/secrets/{configId}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("configId", config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_variables(
        self,
        *,
        app: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelGetListOfAppConfigsV5Response]:
        """Get list of environment variables (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:VARIABLE [READ]&lt;/code&gt;

        Get list of environment variables per app.

        Args:
            app: App Name
            namespace: Game namespace
            limit: Limit
            offset: Offset
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/variables"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetListOfAppConfigsV5Response.from_dict)

    async def create_variable(
        self,
        *,
        app: str,
        body: ApimodelSaveAppConfigV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSaveAppConfigV5Response]:
        """Save an environment variable (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:VARIABLE [CREATE]&lt;/code&gt;

        Save an environment variable.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/variables"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSaveAppConfigV5Response.from_dict)

    async def update_variable(
        self,
        *,
        app: str,
        config_id: str,
        body: ApimodelUpdateAppConfigV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelUpdateAppConfigV5Response]:
        """Update an environment variable (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:VARIABLE [UPDATE]&lt;/code&gt;

        Update an environment variable.

        Args:
            app: App Name
            config_id: Config ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/variables/{configId}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("configId", config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelUpdateAppConfigV5Response.from_dict)

    async def delete_variable(
        self,
        *,
        app: str,
        config_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Delete an environment variable (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:VARIABLE [DELETE]&lt;/code&gt;

        Delete an environment variable by its config id.

        Args:
            app: App Name
            config_id: Config ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/variables/{configId}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("configId", config_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
