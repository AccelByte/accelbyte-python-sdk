# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from .dshub_ws_message_types import DshubMsgTypes
from .dshub_ws_models import *  # noqa: F401, F403
from .dshub_ws_models import __all__ as _ws_model_names
from .dshub_ws_service import IDshubWsService, DshubWsService


class DshubWs(DshubWsService):
    """Dshub WebSocket service. Create one with ``DshubWs(sdk)``.

    Pass ``connection=`` to use a custom WebSocketConnection; the default is
    DefaultWebSocketConnection, which traces frames through ``sdk.debugger``.
    Call ``connect()`` before sending requests.
    """


__all__ = [
    "DshubWs",
    "IDshubWsService",
    "DshubWsService",
    "DshubMsgTypes",
    *_ws_model_names,
]
