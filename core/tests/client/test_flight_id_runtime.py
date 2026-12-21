# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Runtime update of x-flight-id (Core Requirements section 2, Settings-Spec ``flight_id``)."""
import httpx
from accelbyte_sdk import AccelByteSDK

REQ = dict(base_url="https://demo.accelbyte.io", client_id="c", client_secret="s")
URL = "https://demo.accelbyte.io/ping"


async def _send_and_read_flight(respx_mock, sdk, **headers) -> str | None:
    seen: list = []

    def handler(request):
        seen.append(request.headers.get("x-flight-id"))
        return httpx.Response(200)

    respx_mock.get(URL).mock(side_effect=handler)
    builder = sdk.raw().get(URL)
    for key, value in headers.items():
        builder = builder.with_header(key, value)
    result = await builder.execute()
    assert result.is_ok()
    return seen[-1]


async def test_set_flight_id_applies_to_later_requests(respx_mock):
    sdk = AccelByteSDK(**REQ, flight_id="configured-flight")
    try:
        assert await _send_and_read_flight(respx_mock, sdk) == "configured-flight"
        sdk.set_flight_id("runtime-flight")
        assert await _send_and_read_flight(respx_mock, sdk) == "runtime-flight"
    finally:
        await sdk.close()


async def test_set_flight_id_none_reverts_to_configured(respx_mock):
    sdk = AccelByteSDK(**REQ, flight_id="configured-flight")
    try:
        sdk.set_flight_id("runtime-flight")
        sdk.set_flight_id(None)
        assert await _send_and_read_flight(respx_mock, sdk) == "configured-flight"
        sdk.set_flight_id("runtime-flight")
        sdk.set_flight_id("")
        assert await _send_and_read_flight(respx_mock, sdk) == "configured-flight"
    finally:
        await sdk.close()


async def test_caller_flight_header_still_wins_over_runtime_value(respx_mock):
    sdk = AccelByteSDK(**REQ, flight_id="configured-flight")
    try:
        sdk.set_flight_id("runtime-flight")
        assert await _send_and_read_flight(respx_mock, sdk, **{"x-flight-id": "caller-flight"}) == "caller-flight"
    finally:
        await sdk.close()


async def test_default_flight_id_is_generated_once_and_stable(respx_mock):
    sdk = AccelByteSDK(**REQ)
    try:
        first = await _send_and_read_flight(respx_mock, sdk)
        second = await _send_and_read_flight(respx_mock, sdk)
        assert first and first == second == sdk.config.options().flight_id
    finally:
        await sdk.close()
