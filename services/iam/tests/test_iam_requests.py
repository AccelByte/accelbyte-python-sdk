# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json
import urllib.parse
from datetime import datetime, timezone

import httpx
import pytest
import respx

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.services.iam import Iam
from accelbyte_sdk.services.iam.models import (
    AccountCreateUserRequest,
    ModelGetBulkUserBansRequest,
)

BASE = "https://demo.accelbyte.io"


@pytest.fixture
async def iam():
    sdk = AccelByteSDK(base_url=BASE, client_id="cid", client_secret="csec", namespace="ns")
    await sdk.credentials.store_token(
        TokenData(access_token="user-token", expires_in=3600, issued_at=datetime.now(tz=timezone.utc))
    )
    yield Iam(sdk)
    await sdk.close()


@respx.mock
async def test_grant_token_sends_form_and_parses_model(iam):
    route = respx.post(f"{BASE}/iam/v4/oauth/token").mock(
        return_value=httpx.Response(
            200, json={"access_token": "tok123", "expires_in": 3600, "namespace": "ns"}
        )
    )

    result = await iam.oauth2.grant_token(grant_type="client_credentials", extend_exp=True)

    assert result.is_ok()
    assert result.ok.ok is not None and result.ok.accepted is None
    assert result.ok.ok.access_token == "tok123"
    assert result.ok.ok.expires_in == 3600
    form = urllib.parse.parse_qs(route.calls.last.request.content.decode())
    assert form == {"grant_type": ["client_credentials"], "extend_exp": ["true"]}
    assert route.calls.last.request.headers["Authorization"].startswith("Basic ")


@respx.mock
async def test_path_params_query_params_and_default_namespace(iam):
    route = respx.get(url__startswith=f"{BASE}/iam/v3/admin/namespaces/ns/users/u-1/bans").mock(
        return_value=httpx.Response(200, json={"data": []})
    )

    result = await iam.admin.users.list_bans(user_id="u-1", active_only=False, limit=5)

    assert result.is_ok(), result.err
    params = dict(route.calls.last.request.url.params)
    assert params == {"activeOnly": "false", "limit": "5"}
    assert route.calls.last.request.headers["Authorization"] == "Bearer user-token"


@respx.mock
async def test_explicit_namespace_overrides_config(iam):
    route = respx.delete(f"{BASE}/iam/v3/admin/namespaces/other/users/u-1/information").mock(
        return_value=httpx.Response(204)
    )

    result = await iam.admin.users.delete(user_id="u-1", namespace="other")

    assert result.is_ok()
    assert route.called


@respx.mock
async def test_model_body_is_sent_with_wire_names(iam):
    route = respx.post(f"{BASE}/iam/v4/admin/namespaces/ns/users").mock(
        return_value=httpx.Response(201, json={"userId": "u-9", "emailAddress": "a@b.c"})
    )

    result = await iam.admin.users.create(
        body=AccountCreateUserRequest(
            auth_type="EMAILPASSWD",
            country="ID",
            email_address="a@b.c",
            username="user_a",
            display_name="User A",
        )
    )

    assert result.is_ok(), result.err
    assert result.ok.user_id == "u-9"
    assert json.loads(route.calls.last.request.content) == {
        "authType": "EMAILPASSWD",
        "country": "ID",
        "emailAddress": "a@b.c",
        "username": "user_a",
        "displayName": "User A",
    }


@respx.mock
async def test_dict_body_is_sent_as_is(iam):
    route = respx.post(f"{BASE}/iam/v3/admin/namespaces/ns/users/bans").mock(
        return_value=httpx.Response(200, json={"data": []})
    )

    await iam.admin.users.bulk_get_bans(body={"bulkUserId": ["a", "b"]})
    await iam.admin.users.bulk_get_bans(body=ModelGetBulkUserBansRequest(bulk_user_id=["a", "b"]))

    bodies = [json.loads(call.request.content) for call in route.calls]
    assert bodies == [{"bulkUserId": ["a", "b"]}, {"bulkUserId": ["a", "b"]}]


@respx.mock
async def test_http_error_becomes_failed_result_with_ags_code(iam):
    respx.post(f"{BASE}/iam/v4/oauth/token").mock(
        return_value=httpx.Response(401, json={"errorCode": 20006, "errorMessage": "unauthorized access"})
    )

    result = await iam.oauth2.grant_token(grant_type="client_credentials")

    assert result.is_err()
    assert result.err.kind() is ErrorKind.AUTH_ERROR
    assert result.err.ags_code() == "20006"
    assert result.err.message() == "unauthorized access"
    assert result.err.response().status_code == 401


@respx.mock
async def test_transport_error_becomes_failed_result(iam):
    respx.post(f"{BASE}/iam/v4/oauth/token").mock(side_effect=httpx.ConnectError("connection refused"))

    result = await iam.oauth2.grant_token(grant_type="client_credentials")

    assert result.is_err()


@respx.mock
async def test_older_version_warns_and_still_calls_its_endpoint(iam):
    route = respx.post(f"{BASE}/iam/v3/authenticateWithLink").mock(
        return_value=httpx.Response(200, json={"access_token": "t", "expires_in": 1})
    )

    with pytest.warns(DeprecationWarning, match="use authenticate_with_link"):
        result = await iam.oauth2.authenticate_with_link_v3(
            client_id="c", linking_token="l", password="p", username="u"
        )

    assert result.is_ok(), result.err
    assert route.called
