# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.types import LogLevel, ErrorKind, WSState


def test_log_level_ordering():
    assert LogLevel.TRACE < LogLevel.DEBUG < LogLevel.INFO
    assert LogLevel.INFO < LogLevel.WARN < LogLevel.ERROR < LogLevel.OFF


def test_error_kind_values():
    assert ErrorKind.AUTH_ERROR == "auth_error"
    assert ErrorKind.TIMEOUT == "timeout"
    assert ErrorKind.UNKNOWN == "unknown"


def test_ws_state_values():
    assert WSState.DISCONNECTED == "disconnected"
    assert WSState.CONNECTED == "connected"
