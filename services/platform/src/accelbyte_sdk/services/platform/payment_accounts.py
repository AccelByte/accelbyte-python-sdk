# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PaymentAccount,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PaymentAccountsResource:
    """Public payment-accounts endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[PaymentAccount]]:
        """Retrieves a user's saved payment accounts

        [Not supported yet in AGS Shared Cloud] Get payment accounts. Other detail info: Returns: Payment account list

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PAYMENT:ACCOUNT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/payment/accounts"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [PaymentAccount.from_dict(x) for x in d])

    async def delete(
        self,
        *,
        id_: str,
        type_: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a saved payment account

        [Not supported yet in AGS Shared Cloud] Deletes the specified saved payment account.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PAYMENT:ACCOUNT [DELETE]

        Args:
            id_: Payment account id
            namespace: Game namespace
            type_: Payment account type
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/payment/accounts/{type}/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("type", type_)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
