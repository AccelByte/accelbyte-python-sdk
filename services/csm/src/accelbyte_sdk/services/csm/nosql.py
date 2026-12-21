# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreateNoSQLAppDatabaseRequest,
    ApimodelCreateNoSQLDatabaseCredentialRequest,
    ApimodelDeleteNoSQLResourceResponse,
    ApimodelNoSQLAppListResponse,
    ApimodelNoSQLDatabaseCredentialResponse,
    ApimodelNoSQLDatabaseDeleteResponse,
    ApimodelNoSQLDatabaseResponse,
    ApimodelNoSQLResourceResponse,
    ApimodelTunnelInfoResponse,
    NosqlresourceNoSQLResourceConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminNosqlResource:
    """Admin nosql endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create_credentials(
        self,
        *,
        app: str,
        body: ApimodelCreateNoSQLDatabaseCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLDatabaseCredentialResponse]:
        """Creates a NoSQL database credential for an Extend app

        Creates a new database credential for the given Extend app, soft-deleting the previous credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:DATABASECREDENTIALS [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/nosql/credentials"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLDatabaseCredentialResponse.from_dict)

    async def get(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLDatabaseResponse]:
        """Retrieves the NoSQL database for the extend app

        Returns NoSQL database details for the given extend app and game namespace. The `resourceStatus` field indicates the current cluster state: `available` (accessible), `creating` (provisioning), `updating` (applying changes), `starting` (resuming), `stopping` (becoming inaccessible), `stopped` (inaccessible), `deleting` (removal in progress), `maintenance` (under maintenance), `failed` (error state), or `unknown`.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:DATABASES [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/nosql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLDatabaseResponse.from_dict)

    async def create(
        self,
        *,
        app: str,
        body: ApimodelCreateNoSQLAppDatabaseRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLDatabaseResponse]:
        """Creates NoSQL Database for Extend App

        Creates a NoSQL database and its credentials for the given extend app, provisioning it in the shared NoSQL cluster.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:DATABASES [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/nosql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLDatabaseResponse.from_dict)

    async def delete(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLDatabaseDeleteResponse]:
        """Deletes NoSQL Database for Extend App

        Deletes the NoSQL database and its credentials for the given extend app, removing it from the provisioned NoSQL cluster.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:DATABASES [DELETE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/nosql/databases"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLDatabaseDeleteResponse.from_dict)

    async def get_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLResourceResponse]:
        """Retrieves NoSQL cluster information

        Returns NoSQL cluster details for the studio namespace. The `status` field indicates the current cluster state: `available`, `creating`, `updating`, `starting`, `stopping`, `stopped`, `deleting`, `maintenance`, `failed`, or `unknown`.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLResourceResponse.from_dict)

    async def update_cluster(
        self,
        *,
        body: NosqlresourceNoSQLResourceConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLResourceResponse]:
        """Updates the NoSQL cluster configuration

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [UPDATE]`

        Update NoSQL cluster configurations such as min/max DCU (Database Capacity Units) for the NoSQL cluster in the given studio/publisher namespace.
        The cluster must be in an available state to allow configuration updates.

        Configuration update process may take some time to complete, you can check the updated status from the `status` field of the resource response.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLResourceResponse.from_dict)

    async def create_cluster(
        self,
        *,
        body: NosqlresourceNoSQLResourceConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelNoSQLResourceResponse]:
        """Creates NoSQL Cluster

        Provisions a NoSQL database cluster for use by extend apps in the studio. Only one cluster can be created per studio namespace. The provisioning runs asynchronously; check the `status` field for current state.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelNoSQLResourceResponse.from_dict)

    async def delete_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelDeleteNoSQLResourceResponse]:
        """Deletes the NoSQL cluster

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [DELETE]`

        You can only delete the cluster when its status is 'available'.

        Deleting the cluster will:
        - Remove NoSQL integration.
        - Remove all the data from the NoSQL
        - Remove all the credentials, including the Extend App’s credentials.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelDeleteNoSQLResourceResponse.from_dict)

    async def start_cluster(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Starts the NoSQL cluster

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [UPDATE]`

        Start NoSQL cluster.
        You can only start the cluster when its status is 'stopped'.

        Cluster starting process may take some time to complete.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters/start"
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
        """Stops the NoSQL cluster

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [UPDATE]`

        Stop NoSQL cluster.
        You can only start the cluster when its status is 'available'.

        Cluster stopping process may take some time to complete.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/clusters/stop"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_access_tunnel(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelTunnelInfoResponse]:
        """Retrieves the NoSQL access tunnel information

        Returns the NoSQL access tunnel information for a specified game namespace

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:TUNNELS [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/nosql/tunnels"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelTunnelInfoResponse.from_dict)

    async def list_apps(
        self,
        *,
        resource_id: str,
        studio_name: str,
        app_name: str | None = None,
        game_namespace: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> Result[ApimodelNoSQLAppListResponse]:
        """Lists extend apps using the NoSQL cluster

        Lists extend apps using the NoSQL cluster in the given studio namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:NOSQL:CLUSTERS [READ]

        Args:
            resource_id: Unique identifier of the NoSQL cluster resource.
            studio_name: Studio name
            app_name: Filter by app name.
            game_namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{studioName}/nosql/{resourceId}/apps"
            )
            .with_bearer_token()
            .with_path_param("resourceId", resource_id)
            .with_path_param("studioName", studio_name)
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
        return parse(response.ok, ApimodelNoSQLAppListResponse.from_dict)
