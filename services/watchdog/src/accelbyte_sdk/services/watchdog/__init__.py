# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from .watchdog_ws_message_types import WatchdogMsgTypes
from .watchdog_ws_models import *  # noqa: F401, F403
from .watchdog_ws_models import __all__ as _ws_model_names
from .watchdog_ws_service import IWatchdogWsService, WatchdogWsService


class WatchdogWs(WatchdogWsService):
    """Watchdog WebSocket service. Create one with ``WatchdogWs(sdk)``.

    Pass ``connection=`` to use a custom WebSocketConnection; the default is
    DefaultWebSocketConnection, which traces frames through ``sdk.debugger``.
    Call ``connect()`` before sending requests.
    """


__all__ = [
    "WatchdogWs",
    "IWatchdogWsService",
    "WatchdogWsService",
    "WatchdogMsgTypes",
    *_ws_model_names,
]
