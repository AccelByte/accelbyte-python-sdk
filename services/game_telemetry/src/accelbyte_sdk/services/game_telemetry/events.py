# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    PagedResponseGetNamespaceEventResponse,
    TelemetryBody,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class EventsResource:
    """Public events endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def save(
        self,
        *,
        body: list[TelemetryBody] | list[dict[str, Any]],
    ) -> Result[None]:
        """Saves telemetry events to the streaming pipeline

        Sends one or more telemetry events to the streaming pipeline. Each request may include a single event or a batch.

        Format of each event:

        - **EventNamespace (required)**: Namespace of the relevant game in domain name format. Allowed characters: Aa-Zz0-9_.-

        - **EventName (required)**: Name of the event. Allowed characters: Aa-Zz0-9_.-

        - **Payload (required)**: Arbitrary JSON object attached to the event. Maximum size: 1 MB.

        - **ClientTimestamp (optional)**: Timestamp recorded by the client SDK.

        - **DeviceType (optional)**: Device type of the submitting user..
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/game-telemetry/v1/protected/events")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminEventsResource:
    """Admin events endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def search(
        self,
        *,
        device_type: str | None = None,
        end_time: str | None = None,
        event_id: str | None = None,
        event_name: str | None = None,
        event_payload: str | None = None,
        flight_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start_time: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[PagedResponseGetNamespaceEventResponse]:
        """Retrieves telemetry events for a namespace

        Retrieves the paginated list of telemetry events recorded under the specified namespace. Results sort by event timestamp and support offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:TELEMETRY [READ]

        Args:
            namespace: Game namespace
            device_type: Game telemetry DeviceType.
            end_time: End of the time window to query. Defaults to the current UTC time.
            event_id: Game telemetry EventId.
            event_name: Game telemetry EventName.
            event_payload: Event data field to filter by. Format: [object].[field]:[keyword], for example player.username:tom*.
            flight_id: Game telemetry FlightId.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start_time: Start of the time window to query. Defaults to one day before the current UTC time.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/game-telemetry/v1/admin/namespaces/{namespace}/events"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if device_type is not None:
            builder = builder.with_query_param("deviceType", device_type)
        if end_time is not None:
            builder = builder.with_query_param("endTime", end_time)
        if event_id is not None:
            builder = builder.with_query_param("eventId", event_id)
        if event_name is not None:
            builder = builder.with_query_param("eventName", event_name)
        if event_payload is not None:
            builder = builder.with_query_param("eventPayload", event_payload)
        if flight_id is not None:
            builder = builder.with_query_param("flightId", flight_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start_time is not None:
            builder = builder.with_query_param("startTime", start_time)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PagedResponseGetNamespaceEventResponse.from_dict)
