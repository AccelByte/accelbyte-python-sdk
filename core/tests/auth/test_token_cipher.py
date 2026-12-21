# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

from datetime import datetime, timedelta, timezone

from accelbyte_sdk.core.auth.default_credential_manager import DefaultCredentialManager
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.auth.token_cipher import decode_refresh_token, encode_refresh_token
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler
from accelbyte_sdk.core.types.token_data import StoredTokenData, TokenData


def test_cipher_follows_the_cross_language_contract():
    # "abc" XOR "xy" (key cycles) = 0x19 0x1b 0x1b, Base64 "GRsb": the vector shared with the other ports.
    assert encode_refresh_token("abc", "xy") == "GRsb"
    assert decode_refresh_token("GRsb", "xy") == "abc"
    enc = encode_refresh_token("refresh-token-123", "device-9")
    assert enc and enc != "refresh-token-123"
    assert decode_refresh_token(enc, "device-9") == "refresh-token-123"


def test_cipher_edge_cases():
    assert encode_refresh_token("", "dev") == ""
    assert encode_refresh_token(None, "dev") == ""
    assert decode_refresh_token("", "dev") == ""
    assert decode_refresh_token(None, "dev") == ""
    assert decode_refresh_token("***not base64***", "dev") is None
    assert decode_refresh_token("GRsb", "") is None


class RecordingStorage(NoOpTokenStorage):
    def __init__(self):
        self.saved: dict[str, StoredTokenData] = {}

    async def save(self, key, data):
        self.saved[key] = data

    async def load(self, key):
        return self.saved.get(key)

    async def delete(self, key):
        self.saved.pop(key, None)


class Device:
    def __init__(self, device_id):
        self._id = device_id

    def get_device_id(self):
        return self._id


async def test_the_credential_manager_persists_only_cipher_text():
    storage = RecordingStorage()
    mgr = DefaultCredentialManager(token_storage=storage, scheduler=DefaultScheduler(),
                                   debugger=NoOpDebugger(), device_id_provider=Device("dev-1"))
    await mgr.store_token(TokenData(access_token="at", expires_in=3600, issued_at=datetime.now(timezone.utc),
                                    refresh_token="secret-refresh", refresh_expires_in=3600))
    saved = storage.saved["refresh_token"]
    assert saved.encoded_refresh_token not in ("", "secret-refresh")
    assert decode_refresh_token(saved.encoded_refresh_token, "dev-1") == "secret-refresh"
    await mgr.close()


async def test_restore_ignores_an_entry_from_another_device():
    storage = RecordingStorage()
    await storage.save("refresh_token", StoredTokenData(
        encoded_refresh_token="%%%", expires_at=datetime.now(timezone.utc) + timedelta(hours=1)))
    mgr = DefaultCredentialManager(token_storage=storage, scheduler=DefaultScheduler(),
                                   debugger=NoOpDebugger(), device_id_provider=Device("dev-1"))
    called = []

    async def refresh(rt):
        called.append(rt)
        raise AssertionError("must not refresh with an undecodable token")

    mgr.set_refresh_fn(refresh)
    await mgr.restore()
    assert called == []
    assert await storage.load("refresh_token") is None
    await mgr.close()
