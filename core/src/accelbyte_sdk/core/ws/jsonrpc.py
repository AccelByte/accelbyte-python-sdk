# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""JSON-RPC 2.0 wire format (Chat v2).

Requests are plain JSON — ``{"jsonrpc":"2.0","id":"<str>","method":"...","params":{...}}``.
The ``X-Ab-RpcEnvelopeStart`` / ``X-Ab-RpcEnvelopeEnd`` connect headers ask
the SERVER to wrap its messages in ``CaSr`` ... ``CaEd``; a message may span
several WS frames, so inbound frames go through :class:`FragmentAssembler`.

Responses carry ``id`` (string or number on the wire, normalised to ``str``)
plus ``result`` or ``error``; server events carry no ``id`` and are dispatched
by ``method`` with ``params`` as the payload.
"""

from __future__ import annotations
import json
from typing import Any

from accelbyte_sdk.core.ws.codec import WsFrame

FRAME_START = "CaSr"
FRAME_END = "CaEd"

#: Connect headers that negotiate the server-side envelope markers.
ENVELOPE_HEADERS: dict[str, str] = {
    "X-Ab-RpcEnvelopeStart": FRAME_START,
    "X-Ab-RpcEnvelopeEnd": FRAME_END,
}


class FragmentAssembler:
    """Reassembles messages delimited by start/end markers.

    A frame with neither marker, while no assembly is in progress, is a
    complete unframed message.
    """

    def __init__(self, start: str = FRAME_START, end: str = FRAME_END) -> None:
        self.start = start
        self.end = end
        self._cache: str | None = None

    def reset(self) -> None:
        self._cache = None

    def process(self, frame: str) -> str | None:
        """Feed one WS text frame; return the complete message or ``None``."""
        has_start = frame.startswith(self.start)
        has_end = frame.endswith(self.end) and len(frame) >= len(self.start) * has_start + len(self.end)

        if has_start and has_end:
            self._cache = None
            return frame[len(self.start) : len(frame) - len(self.end)]
        if not has_start and not has_end and self._cache is None:
            return frame
        if not has_end:
            if has_start:
                self._cache = frame[len(self.start) :]
            else:
                self._cache = (self._cache or "") + frame
            return None
        complete = (self._cache or "") + frame[: len(frame) - len(self.end)]
        self._cache = None
        return complete


def encode(msg_id: str | None, method: str, params: Any = None) -> str:
    msg: dict[str, Any] = {"jsonrpc": "2.0"}
    if msg_id is not None:
        msg["id"] = msg_id
    msg["method"] = method
    msg["params"] = {} if params is None else params
    return json.dumps(msg, separators=(",", ":"))


def parse(raw: str) -> WsFrame | None:
    """Parse one complete (already reassembled) JSON-RPC message."""
    text = raw.strip()
    if not text:
        return None
    try:
        obj = json.loads(text)
    except ValueError:
        return None
    if not isinstance(obj, dict):
        return None
    method = obj.get("method") or ""
    raw_id = obj.get("id")
    if raw_id is None:
        return WsFrame(type=method, payload=obj.get("params"))
    if isinstance(raw_id, bool):
        return None
    msg_id = raw_id if isinstance(raw_id, str) else json.dumps(raw_id)
    error = obj.get("error")
    return WsFrame(type=method, id=msg_id, payload=obj.get("result"), error=error)


class JsonRpcCodec:
    """``WsCodec`` for JSON-RPC 2.0 with CaSr/CaEd server framing."""

    supports_correlation = True

    def __init__(self, start: str = FRAME_START, end: str = FRAME_END) -> None:
        self._assembler = FragmentAssembler(start, end)

    def encode(self, msg_type: str, msg_id: str | None, payload: Any) -> str:
        return encode(msg_id, msg_type, payload)

    def decode(self, raw: str) -> list[WsFrame]:
        message = self._assembler.process(raw)
        if message is None:
            return []
        frame = parse(message)
        return [] if frame is None else [frame]

    def reset(self) -> None:
        self._assembler.reset()


__all__ = [
    "ENVELOPE_HEADERS",
    "FRAME_END",
    "FRAME_START",
    "FragmentAssembler",
    "JsonRpcCodec",
    "encode",
    "parse",
]
