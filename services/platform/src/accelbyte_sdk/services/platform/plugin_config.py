# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    GrpcServerInfo,
    LootBoxPluginConfigInfo,
    LootBoxPluginConfigUpdate,
    RevocationPluginConfigInfo,
    RevocationPluginConfigUpdate,
    SectionPluginConfigInfo,
    SectionPluginConfigUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPluginConfigResource:
    """Admin plugin-config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_loot_box(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[LootBoxPluginConfigInfo]:
        """Retrieves the lootbox plugin configuration

        Get lootbox plugin config.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/lootbox"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LootBoxPluginConfigInfo.from_dict)

    async def update_loot_box(
        self,
        *,
        body: LootBoxPluginConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[LootBoxPluginConfigInfo]:
        """Updates the lootbox plugin configuration

        Update lootbox plugin config. Other detail info: Returns: updated service plugin config

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/lootbox"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LootBoxPluginConfigInfo.from_dict)

    async def delete_loot_box(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the lootbox plugin configuration

        Deletes the lootbox plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/lootbox"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upload_loot_box_certificate(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[LootBoxPluginConfigInfo]:
        """Uploads the lootbox plugin TLS certificate

        Uploads a TLS certificate for the lootbox plugin custom configuration. Returns the updated plugin configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[UPDATE]

        Args:
            namespace: Game namespace
            file: TLS certificate file (PEM format) for the lootbox plugin's custom gRPC connection.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/lootbox/customConfig/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LootBoxPluginConfigInfo.from_dict)

    async def get_loot_box_grpc(
        self,
        *,
        force: bool | None = None,
        namespace: str | None = None,
    ) -> Result[GrpcServerInfo]:
        """Retrieves lootbox plugin gRPC server information

        Get lootbox plugin gRPC info.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[READ]

        Args:
            namespace: Game namespace
            force: When true, forces a fresh connection check rather than returning cached information.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/lootbox/grpcInfo"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if force is not None:
            builder = builder.with_query_param("force", force)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GrpcServerInfo.from_dict)

    async def get_section(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[SectionPluginConfigInfo]:
        """Retrieves the section plugin configuration

        Get section plugin config.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/section"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SectionPluginConfigInfo.from_dict)

    async def update_section(
        self,
        *,
        body: SectionPluginConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[SectionPluginConfigInfo]:
        """Updates the section plugin configuration

        Update section config. Other detail info: Returns: updated service plugin config

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/section"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SectionPluginConfigInfo.from_dict)

    async def delete_loot_section(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the section plugin configuration

        Delete section plugin config.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/section"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upload_section_certificate(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[SectionPluginConfigInfo]:
        """Uploads the section plugin TLS certificate

        Uploads a TLS certificate for the section plugin custom configuration. Returns the updated plugin configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:CATALOG[UPDATE]

        Args:
            namespace: Game namespace
            file: TLS certificate file (PEM format) for the section plugin's custom gRPC connection.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/catalog/plugins/section/customConfig/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SectionPluginConfigInfo.from_dict)

    async def get_revocation(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[RevocationPluginConfigInfo]:
        """Retrieves the revocation plugin config

        Get revocation plugin config.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:REVOCATION[READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/plugins/revocation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationPluginConfigInfo.from_dict)

    async def update_revocation(
        self,
        *,
        body: RevocationPluginConfigUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RevocationPluginConfigInfo]:
        """Updates the revocation plugin config

        Update revocation plugin config. Other detail info: Returns: updated service plugin config

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:REVOCATION[UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/plugins/revocation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationPluginConfigInfo.from_dict)

    async def delete_revocation(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the revocation plugin config

        Deletes the revocation plugin configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:REVOCATION[DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/plugins/revocation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upload_revocation_certificate(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[RevocationPluginConfigInfo]:
        """Upload revocation plugin custom config tls cert

        Upload revocation plugin custom config tls cert.Other detail info: &lt;ul&gt;&lt;li&gt;&lt;i&gt;Returns&lt;/i&gt;: updated service plugin config&lt;/li&gt;&lt;/ul&gt;

        Required permission: ADMIN:NAMESPACE:{namespace}:PLUGIN:REVOCATION[UPDATE]
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/revocation/plugins/revocation/customConfig/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RevocationPluginConfigInfo.from_dict)
