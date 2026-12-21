# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreateSQLAppDatabaseRequest,
    ApimodelCreateSQLDatabaseCredentialRequest,
    ApimodelDeleteSQLResourceResponse,
    ApimodelSQLAppListResponse,
    ApimodelSQLDatabaseCredentialResponse,
    ApimodelSQLDatabaseDeleteResponse,
    ApimodelSQLDatabaseResponse,
    ApimodelSQLResourceResponse,
    SqlresourceSQLResourceConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminSqlResource:
    """Admin sql endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create_credentials(
        self,
        *,
        app: str,
        body: ApimodelCreateSQLDatabaseCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSQLDatabaseCredentialResponse]:
        """Creates a SQL database credential for an Extend app

        Creates a new database credential for the customer. This will soft-delete the old credential and create a new one.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:DATABASECREDENTIALS [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/sql/credentials"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLDatabaseCredentialResponse.from_dict)

    async def get(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelSQLDatabaseResponse]:
        """Retrieves the SQL database for an Extend app

        Returns information about the SQL database associated with the given Extend app.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:DATABASES [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/sql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLDatabaseResponse.from_dict)

    async def create(
        self,
        *,
        app: str,
        body: ApimodelCreateSQLAppDatabaseRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSQLDatabaseResponse]:
        """Creates SQL Database for Extend App

        Creates a SQL database and its credentials for the given Extend app.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:DATABASES [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/sql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLDatabaseResponse.from_dict)

    async def delete(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelSQLDatabaseDeleteResponse]:
        """Deletes SQL Database for Extend App

        Deletes the SQL database and its credentials for the given Extend app.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:DATABASES [DELETE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/sql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLDatabaseDeleteResponse.from_dict)

    async def get_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelSQLResourceResponse]:
        """Retrieves SQL cluster information

        Returns information about the SQL cluster for the studio or publisher namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [READ]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLResourceResponse.from_dict)

    async def update_cluster(
        self,
        *,
        body: SqlresourceSQLResourceConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSQLResourceResponse]:
        """Updates SQL cluster configuration

        Update SQL cluster configurations such as min/max ACU (AuroraDB Capacity Units) for the SQL cluster in the given studio/publisher namespace.
        The cluster must be in an available state to allow configuration updates.

        Configuration update process may take some time to complete, you can check the updated status from the `status` field of the resource response.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [UPDATE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLResourceResponse.from_dict)

    async def create_cluster(
        self,
        *,
        body: SqlresourceSQLResourceConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelSQLResourceResponse]:
        """Creates SQL Cluster

        Provisions a SQL database cluster and its instances for use by Extend apps in the game namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [CREATE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLResourceResponse.from_dict)

    async def delete_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelDeleteSQLResourceResponse]:
        """Deletes the SQL cluster

        You can only delete the cluster when its status is &#34;available&#34;.

        Deleting the cluster will:
        - Remove SQL integration.
        - Remove all the data from the SQL
        - Remove all the credentials, including the Extend App’s credentials.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [DELETE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelDeleteSQLResourceResponse.from_dict)

    async def start_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Starts the SQL cluster

        Start SQL cluster.
        You can only start the cluster when its status is &#34;stopped&#34;.

        Cluster starting process may take some time to complete.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [UPDATE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters/start"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def stop_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Stops the SQL cluster

        Stop SQL cluster.
        You can only start the cluster when its status is &#34;available&#34;.

        Cluster stopping process may take some time to complete.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [UPDATE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/clusters/stop"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_apps(
        self,
        *,
        resource_id: str,
        app_name: str | None = None,
        game_namespace: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelSQLAppListResponse]:
        """Lists Extend apps using a SQL cluster

        Lists the Extend apps using a SQL database in the given namespace and SQL cluster. Results are paginated with the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:SQL:CLUSTERS [READ]

        Args:
            namespace: Studio name
            resource_id: Identifier of the SQL cluster whose Extend apps are listed.
            app_name: Filter by app name.
            game_namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/sql/{resourceId}/apps"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resourceId", resource_id)
        )
        if app_name is not None:
            builder = builder.with_query_param("appName", app_name)
        if game_namespace is not None:
            builder = builder.with_query_param("gameNamespace", game_namespace)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelSQLAppListResponse.from_dict)
