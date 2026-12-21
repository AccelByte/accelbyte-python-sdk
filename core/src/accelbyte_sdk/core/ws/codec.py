# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Wire-format codec contract shared by the WS service base and the codecs."""

from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Protocol


@dataclass
class WsFrame:
    """One decoded inbound message, normalised across wire formats.

    ``type``     the dispatch key (awesomeformat ``type``, JSON-RPC ``method``,
                 envelope ``topic``, keyed-json key).
    ``id``       correlation id as a string, or ``None`` when absent.
    ``payload``  what handlers and request callers receive: the awesomeformat
                 field map, the JSON-RPC ``result`` (responses) or ``params``
                 (events), the envelope ``payload``, the keyed-json value.
    ``error``    the JSON-RPC ``error`` object of a failed response, else None.
    """

    type: str
    id: str | None = None
    payload: Any = None
    error: Any = None


class WsCodec(Protocol):
    """Encodes outbound and decodes inbound messages of one wire format."""

    #: False when the format has no request/response correlation (keyed-json).
    supports_correlation: bool

    def encode(self, msg_type: str, msg_id: str | None, payload: Any) -> str: ...

    def decode(self, raw: str) -> list[WsFrame]:
        """Decode one raw text frame. May return no frame (malformed input, or
        a fragment of a message that is still being reassembled)."""
        ...

    def reset(self) -> None:
        """Drop any partial state (called on every connect)."""
        ...


__all__ = ["WsCodec", "WsFrame"]
