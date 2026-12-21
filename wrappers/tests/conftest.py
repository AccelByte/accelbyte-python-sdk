# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

from collections.abc import Awaitable, Callable
from datetime import datetime, timezone
from unittest.mock import create_autospec

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.clock import NoOpServerTimeClock
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, ResponseInfo
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.services.iam.models import (
    OauthmodelTokenResponse,
    OauthmodelTokenWithDeviceCookieResponse,
)
from accelbyte_sdk.services.iam.oauth2 import GrantByPlatformResult, GrantTokenResult, Oauth2Resource
from accelbyte_sdk.wrappers.iam.oauth2 import OAuth2Wrapper

BASE = "https://demo.accelbyte.io"


class FakeCredentialManager:
    """In-memory credential manager that records the order of calls made on it."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.listeners: dict[str, Callable[[TokenData | None], None]] = {}
        self.token: TokenData | None = None
        self.refresh_fn: Callable[[str | None], Awaitable[TokenData]] | None = None

    stored_refresh_token: str | None = None

    async def load_stored_refresh_token(self) -> str | None:
        return self.stored_refresh_token

    async def get_valid_token(self) -> Result[str]:
        if self.token is None:
            return Result.failure(ErrorContext(ErrorKind.AUTH_ERROR, "no token"))
        return Result.success(self.token.access_token)

    async def store_token(self, token: TokenData) -> None:
        self.calls.append("store_token")
        self.token = token
        for fn in list(self.listeners.values()):
            fn(token)

    async def clear_token(self) -> None:
        self.calls.append("clear_token")
        self.token = None
        for fn in list(self.listeners.values()):
            fn(None)

    async def on_bearer_rejected(self, rejected_token: str | None = None) -> None:
        pass

    def set_refresh_fn(self, fn) -> None:
        self.calls.append("set_refresh_fn" if fn is not None else "set_refresh_fn(None)")
        self.refresh_fn = fn

    def add_token_listener(self, listener_id: str, fn) -> None:
        self.listeners[listener_id] = fn

    def remove_token_listener(self, listener_id: str) -> None:
        self.listeners.pop(listener_id, None)

    async def restore(self) -> None:
        pass

    async def close(self) -> None:
        pass


class FixedDeviceId:
    def __init__(self, device_id: str | None) -> None:
        self._device_id = device_id

    def get_device_id(self) -> str | None:
        return self._device_id


def make_sdk(creds=None, device_id: str | None = "device-1") -> AccelByteSDK:
    return AccelByteSDK(
        base_url=BASE,
        client_id="cid",
        client_secret="csec",
        namespace="ns",
        credential_manager=creds,
        device_id_provider=FixedDeviceId(device_id),
        server_time=NoOpServerTimeClock(),  # no background HTTP in unit tests
    )


def grant_response(access: str | None, refresh: str | None) -> GrantTokenResult:
    """A 200 answer of the canonical v4 grant: the union with only ``ok`` set."""
    return GrantTokenResult(ok=grant_model(access, refresh))


def grant_model(access: str | None, refresh: str | None) -> OauthmodelTokenWithDeviceCookieResponse:
    return OauthmodelTokenWithDeviceCookieResponse(
        access_token=access,
        refresh_token=refresh,
        expires_in=3600,
        refresh_expires_in=86400,
        token_type="Bearer",
        user_id="user-1",
        namespace="ns",
        permissions=[],
        scope="",
    )


def platform_response(access: str | None, refresh: str | None) -> GrantByPlatformResult:
    return GrantByPlatformResult(ok=platform_model(access, refresh))


def platform_model(access: str | None, refresh: str | None) -> OauthmodelTokenResponse:
    return OauthmodelTokenResponse(
        access_token=access,
        refresh_token=refresh,
        expires_in=3600,
        token_type="Bearer",
        user_id="user-1",
        namespace="ns",
        permissions=[],
        scope="",
    )


def ok(value) -> Result:
    return Result.success(value)


def err(message: str, status: int = 401) -> Result:
    return Result.failure(ErrorContext(
        ErrorKind.AUTH_ERROR if status == 401 else ErrorKind.CLIENT_ERROR,
        message,
        ags_code="10213",
        response=ResponseInfo(status_code=status),
    ))


def token(access: str, refresh: str | None) -> TokenData:
    return TokenData(
        access_token=access,
        refresh_token=refresh,
        expires_in=3600,
        refresh_expires_in=86400,
        user_id="user-1",
        issued_at=datetime.now(timezone.utc),
    )


class Harness:
    """A wrapper wired to a recording credential manager and an autospec'd Oauth2Resource."""

    def __init__(self, device_id: str | None = "device-1") -> None:
        self.creds = FakeCredentialManager()
        self.sdk = make_sdk(self.creds, device_id)
        self.oauth2 = create_autospec(Oauth2Resource, instance=True)
        self.wrapper = OAuth2Wrapper(self.sdk, oauth2=self.oauth2, jwt_validator=None)

    # Re-exported so test modules need no import from conftest.
    grant_response = staticmethod(grant_response)
    platform_response = staticmethod(platform_response)
    ok = staticmethod(ok)
    err = staticmethod(err)
    token = staticmethod(token)


@pytest.fixture
async def h():
    harness = Harness()
    yield harness
    await harness.sdk.close()


@pytest.fixture
async def make_harness():
    created: list[Harness] = []

    def factory(device_id: str | None = "device-1") -> Harness:
        harness = Harness(device_id)
        created.append(harness)
        return harness

    yield factory
    for harness in created:
        await harness.sdk.close()
