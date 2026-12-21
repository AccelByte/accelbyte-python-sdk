# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from enum import IntEnum, Enum


class LogLevel(IntEnum):
    TRACE = 0
    DEBUG = 1
    INFO = 2
    WARN = 3
    ERROR = 4
    OFF = 5


class ErrorKind(str, Enum):
    CANCELLED = "cancelled"
    TIMEOUT = "timeout"
    NETWORK_UNREACHABLE = "network_unreachable"
    AUTH_ERROR = "auth_error"
    RATE_LIMITED = "rate_limited"
    CLIENT_ERROR = "client_error"
    SERVER_ERROR = "server_error"
    PARSE_ERROR = "parse_error"
    CONFIG_ERROR = "config_error"
    UNKNOWN = "unknown"


class WSState(str, Enum):
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    DISCONNECTING = "disconnecting"
