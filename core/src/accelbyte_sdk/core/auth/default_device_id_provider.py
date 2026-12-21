# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import hashlib
import hmac
import os
import uuid
from pathlib import Path
from accelbyte_sdk.core.interfaces.device_id_provider import DeviceIdProvider

_DEFAULT_PERSIST_PATH = Path.home() / ".accelbyte" / "device_id"
# Multicast (group) bit of the first octet of a 48-bit MAC, as a bit of the integer from uuid.getnode().
_MULTICAST_BIT = 1 << 40


def _hmac_sha1_hex(message: str, key: str) -> str:
    """HMAC-SHA1 of ``message`` keyed with UTF-8 ``key``, lower-case hex (Swappable-Interfaces section 10).

    An empty key (no publisher namespace) falls back to a single zero byte.
    """
    key_bytes = key.encode("utf-8") if key else b"\x00"
    return hmac.new(key_bytes, message.encode("utf-8"), hashlib.sha1).hexdigest()


def _mac_string() -> str | None:
    """MAC as 12 lower-case hex digits, or None when no hardware address is usable.

    uuid.getnode() returns a random number with the multicast bit set when it finds no
    hardware address, so that case counts as "no MAC". The raw MAC is never stored or logged.
    """
    try:
        node = uuid.getnode()
    except Exception:
        return None
    if node == 0 or node & _MULTICAST_BIT:
        return None
    return f"{node:012x}"


class DefaultDeviceIdProvider(DeviceIdProvider):
    def __init__(self, persist_path: Path | None = None, publisher_namespace: str | None = None) -> None:
        self._id: str | None = None
        self._persist_path = persist_path if persist_path is not None else _DEFAULT_PERSIST_PATH
        # HMAC key for the MAC-derived id: publisher namespace (already falls back to namespace in config).
        self._hmac_key = publisher_namespace or ""

    def get_device_id(self) -> str:
        if self._id is not None:
            return self._id
        self._id = self._resolve()
        return self._id

    def _resolve(self) -> str:
        # Level 1 (engine device id) is not applicable to this SDK.
        # Level 2: previously persisted id; wins over everything below.
        if self._persist_path.exists():
            try:
                stored = self._persist_path.read_text(encoding="utf-8").strip()
                if stored:
                    return stored
            except OSError:
                pass
        # Level 3: HMAC of the MAC; level 4: new random GUID. Either result is persisted at the level 2 path.
        mac = _mac_string()
        new_id = _hmac_sha1_hex(mac, self._hmac_key) if mac is not None else str(uuid.uuid4())
        self._persist(new_id)
        return new_id

    def _persist(self, device_id: str) -> None:
        try:
            self._persist_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self._persist_path.with_suffix(".tmp")
            tmp.write_text(device_id, encoding="utf-8")
            os.replace(tmp, self._persist_path)
            # Restrict to owner-read/write only; best-effort, no-op on Windows.
            try:
                self._persist_path.chmod(0o600)
            except OSError:
                pass
        except OSError:
            pass
