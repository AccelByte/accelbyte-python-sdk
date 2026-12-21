# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""JSON envelope wire format (DSHub).

Inbound: ``{"MessageID":"","Code":200,"topic":"<wire-key>","payload":{...}}``.
``topic`` selects the handler and the notification fields live inside
``payload`` (a JSON object, or a string holding one). A message without a
``payload`` key falls back to its top-level fields.

Outbound: ``{"topic":"<wire-key>","id":"<str>","payload":{...}}`` (``id`` only
when a response is awaited; a response is matched on its top-level ``id``).
"""

from __future__ import annotations
import json
from typing import Any

from accelbyte_sdk.core.ws.codec import WsFrame

_ENVELOPE_KEYS = ("topic", "id")


def encode(topic: str, msg_id: str | None, payload: Any = None) -> str:
    msg: dict[str, Any] = {"topic": topic}
    if msg_id is not None:
        msg["id"] = msg_id
    msg["payload"] = {} if payload is None else payload
    return json.dumps(msg, separators=(",", ":"))


def parse(raw: str) -> WsFrame | None:
    text = raw.strip()
    if not text:
        return None
    try:
        obj = json.loads(text)
    except ValueError:
        return None
    if not isinstance(obj, dict):
        return None

    if "payload" in obj:
        payload = obj["payload"]
        if isinstance(payload, str):
            try:
                payload = json.loads(payload) if payload.strip() else {}
            except ValueError:
                pass
    else:
        payload = {k: v for k, v in obj.items() if k not in _ENVELOPE_KEYS}

    raw_id = obj.get("id")
    msg_id = None if raw_id is None or isinstance(raw_id, bool) else str(raw_id)
    return WsFrame(type=str(obj.get("topic") or ""), id=msg_id, payload=payload)


class JsonEnvelopeCodec:
    """``WsCodec`` for the ``{"topic":...,"payload":{...}}`` envelope."""

    supports_correlation = True

    def encode(self, msg_type: str, msg_id: str | None, payload: Any) -> str:
        return encode(msg_type, msg_id, payload)

    def decode(self, raw: str) -> list[WsFrame]:
        frame = parse(raw)
        return [] if frame is None else [frame]

    def reset(self) -> None:
        pass


__all__ = ["JsonEnvelopeCodec", "encode", "parse"]
