# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelNativeUserBlockRequest,
    ModelNativeUserBlockResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class BlocksResource:
    """Public blocks endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync(
        self,
        *,
        body: list[ModelNativeUserBlockRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[list[ModelNativeUserBlockResponse]]:
        """Syncs the current user's blocked list with linked native first-party platform accounts

        Sync blocked user using server to server call to native first party server.
                                        Supported platforms:
                                        ps5, ps4 and pspc : the default environment would be sp-int, can be override using psnEnv.
                                        psnEnv consist of sp-int (default), prod-qa, np

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/lobby/sync/namespaces/{namespace}/me/block"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelNativeUserBlockResponse.from_dict(x) for x in d],
        )
