# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    TicketAcquireRequest,
    TicketAcquireResult,
    TicketBoothID,
    TicketDynamicInfo,
    TicketSaleDecrementRequest,
    TicketSaleIncrementRequest,
    TicketSaleIncrementResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTicketsResource:
    """Admin tickets endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_dynamic(
        self,
        *,
        booth_name: str,
        namespace: str | None = None,
    ) -> Result[TicketDynamicInfo]:
        """Retrieves ticket dynamic data

        [SERVICE COMMUNICATION ONLY] Get ticket(code/key) dynamic based on booth name. Other detail info: Returns: ticket dynamic

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            booth_name: Booth name to retrieve ticket dynamic data for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/tickets/{boothName}"
            )
            .with_bearer_token()
            .with_path_param("boothName", booth_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TicketDynamicInfo.from_dict)

    async def decrement(
        self,
        *,
        booth_name: str,
        body: TicketSaleDecrementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Decrements ticket sale count

        &lt;b&gt;[SERVICE COMMUNICATION ONLY]&lt;/b&gt; Decrease ticket(code/key) sale if requested orderNo is already increased.

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [UPDATE]

        Args:
            booth_name: Booth name whose ticket sale to decrement.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/tickets/{boothName}/decrement"
            )
            .with_bearer_token()
            .with_path_param("boothName", booth_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_booth_id(
        self,
        *,
        booth_name: str,
        namespace: str | None = None,
    ) -> Result[TicketBoothID]:
        """Retrieves the ticket booth ID

        Get ticket(code/key) booth ID. Other detail info: Returns: ticket booth id

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [READ]

        Args:
            booth_name: Booth name to retrieve the identifier for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/tickets/{boothName}/id"
            )
            .with_bearer_token()
            .with_path_param("boothName", booth_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TicketBoothID.from_dict)

    async def increment(
        self,
        *,
        booth_name: str,
        body: TicketSaleIncrementRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[TicketSaleIncrementResult]:
        """Increments ticket sale count

        [SERVICE COMMUNICATION ONLY] increase ticket(code/key) sale. Other detail info: Returns: Ticket sale increment result

        Required permission: ADMIN:NAMESPACE:{namespace}:TICKET [UPDATE]

        Args:
            booth_name: Booth name whose ticket sale to increment.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/tickets/{boothName}/increment"
            )
            .with_bearer_token()
            .with_path_param("boothName", booth_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TicketSaleIncrementResult.from_dict)

    async def acquire(
        self,
        *,
        booth_name: str,
        user_id: str,
        body: TicketAcquireRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[TicketAcquireResult]:
        """Acquires a ticket from a booth for a user

        [SERVICE COMMUNICATION ONLY] Acquires a ticket (code or key) from the specified booth for a user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:TICKET [CREATE]

        Args:
            booth_name: Name of the ticket booth to acquire from.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/users/{userId}/tickets/{boothName}"
            )
            .with_bearer_token()
            .with_path_param("boothName", booth_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, TicketAcquireResult.from_dict)
