# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelRetentionSettingsResponse,
    ModelUpdateRetentionSettingsRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminRetentionResource:
    """Admin retention endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelRetentionSettingsResponse]:
        """Gets the retention settings of a namespace

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:RETENTION [READ]
        Returns the effective retention settings of the namespace. source is default when the namespace has no stored settings (the service default cleanup mode applies) and stored otherwise.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/retention"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRetentionSettingsResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelUpdateRetentionSettingsRequest | dict[str, Any],
        allow_new: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelRetentionSettingsResponse]:
        """Sets the retention cleanup mode of a namespace

        - Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE:RETENTION [UPDATE]
        Sets cleanupMode (off, report or delete) of the namespace; readFilter follows the mode (off turns it off unless rows were already deleted, then it stays on and a warning is returned). Needs a user token and a valid RETENTION_RELEASE_DATE on the service.
        The namespace must have at least one challenge unless allowNew=true. If the settings changed between the read and the write the call fails with 409: read them again and retry.
        A change is effective on all pods within about 30 seconds; the cleanup job uses the setting from its next run.
        #### Request body:
        - cleanupMode: one of off, report, delete. No other field is accepted.

        Args:
            namespace: Game namespace
            allow_new: Allow creating settings for a namespace without any challenge
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/retention"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if allow_new is not None:
            builder = builder.with_query_param("allowNew", allow_new)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelRetentionSettingsResponse.from_dict)
