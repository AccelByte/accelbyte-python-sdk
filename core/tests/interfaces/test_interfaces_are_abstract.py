# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
from accelbyte_sdk.core.interfaces import (
    CacheManager,
    ConfigProvider,
    CredentialManager,
    Debugger,
    DeviceIdProvider,
    HttpClient,
    HttpRetry,
    Scheduler,
    SchedulerHandle,
    ServerTimeClock,
    TokenStorage,
    WebSocketConnection,
)


def test_all_interfaces_are_abstract():
    for iface in [
        HttpClient, CredentialManager, ConfigProvider, Debugger,
        HttpRetry, CacheManager, TokenStorage, DeviceIdProvider,
        Scheduler, SchedulerHandle, ServerTimeClock, WebSocketConnection,
    ]:
        with pytest.raises(TypeError):
            iface()  # type: ignore
