# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

from accelbyte_sdk.core.ws.codec import WsFrame


def parse(raw: str) -> dict[str, str] | None:
    if not raw:
        return None
    lines = [ln for ln in raw.splitlines() if ln.strip()]
    if not lines or not lines[0].startswith("type:"):
        return None
    result: dict[str, str] = {}
    for line in lines:
        if ":" in line:
            key, _, value = line.partition(":")
            result[key.strip()] = value.strip()
    return result if result else None


def serialize(fields: dict[str, str]) -> str:
    parts: list[str] = []
    if "type" in fields:
        parts.append(f"type: {fields['type']}")
    for k, v in fields.items():
        if k != "type":
            parts.append(f"{k}: {v}")
    return "\n".join(parts)


def parse_list(value: str) -> list[str]:
    if not value:
        return []
    value = value.strip()
    if value.startswith("["):
        value = value[1:]
    if value.endswith("]"):
        value = value[:-1]
    return [item.strip() for item in value.split(",") if item.strip()]


class AwesomeFormatCodec:
    """``WsCodec`` for the Lobby awesomeformat (``key: value`` lines).

    Frames carry the full field map (``type``, ``id``, ``code`` included) as
    their payload, so generated models read every wire field.
    """

    supports_correlation = True

    def encode(self, msg_type: str, msg_id: str | None, payload: dict[str, str] | None) -> str:
        merged: dict[str, str] = {"type": msg_type}
        if msg_id is not None:
            merged["id"] = msg_id
        merged.update(payload or {})
        return serialize(merged)

    def decode(self, raw: str) -> list[WsFrame]:
        fields = parse(raw)
        if fields is None:
            return []
        msg_id: str | None = None
        raw_id = fields.get("id")
        if raw_id is not None:
            try:
                msg_id = str(int(raw_id))
            except (ValueError, TypeError):
                msg_id = None
        return [WsFrame(type=fields.get("type", ""), id=msg_id, payload=fields)]

    def reset(self) -> None:
        pass
