# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Keyed JSON wire format (AMS watchdog).

Every message is a one-key object: ``{"<wire-key>": <payload>}``, e.g.
``{"ready":{"dsid":"ds_..."}}``, ``{"heartbeat":{}}``, ``{"drain":{...}}``.
There is no request/response correlation: requests are fire-and-forget and
inbound messages are notifications dispatched by their key.
"""

from __future__ import annotations
import json
from typing import Any

from accelbyte_sdk.core.ws.codec import WsFrame


def encode(key: str, payload: Any = None) -> str:
    return json.dumps({key: {} if payload is None else payload}, separators=(",", ":"))


def parse(raw: str) -> WsFrame | None:
    text = raw.strip()
    if not text:
        return None
    try:
        obj = json.loads(text)
    except ValueError:
        return None
    if not isinstance(obj, dict) or not obj:
        return None
    key, value = next(iter(obj.items()))
    return WsFrame(type=str(key), payload=value)


class KeyedJsonCodec:
    """``WsCodec`` for ``{"<wire-key>": <payload>}`` messages."""

    supports_correlation = False

    def encode(self, msg_type: str, msg_id: str | None, payload: Any) -> str:
        return encode(msg_type, payload)

    def decode(self, raw: str) -> list[WsFrame]:
        frame = parse(raw)
        return [] if frame is None else [frame]

    def reset(self) -> None:
        pass


__all__ = ["KeyedJsonCodec", "encode", "parse"]
