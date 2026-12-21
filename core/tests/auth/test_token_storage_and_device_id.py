# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from datetime import datetime, timezone
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.auth.default_device_id_provider import DefaultDeviceIdProvider
from accelbyte_sdk.core.types.token_data import StoredTokenData


async def test_noop_storage_load_returns_none():
    s = NoOpTokenStorage()
    result = await s.load("any_key")
    assert result is None


async def test_noop_storage_save_and_delete_are_no_ops():
    s = NoOpTokenStorage()
    data = StoredTokenData(encoded_refresh_token="abc", expires_at=datetime.now(timezone.utc))
    await s.save("key", data)
    await s.delete("key")
    assert await s.load("key") is None


def test_device_id_is_stable(tmp_path):
    p = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id")
    id1 = p.get_device_id()
    id2 = p.get_device_id()
    assert id1 == id2
    assert len(id1) > 0


def test_device_id_is_string(tmp_path):
    p = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id")
    assert isinstance(p.get_device_id(), str)


def test_device_id_falls_back_to_new_id_when_file_unreadable(tmp_path, monkeypatch):
    path = tmp_path / "device_id"
    path.write_text("existing_id", encoding="utf-8")

    import pathlib

    original_read_text = pathlib.Path.read_text

    def raise_on_read(self, *args, **kwargs):
        if self == path:
            raise OSError("permission denied")
        return original_read_text(self, *args, **kwargs)

    monkeypatch.setattr(pathlib.Path, "read_text", raise_on_read)
    p = DefaultDeviceIdProvider(persist_path=path)
    device_id = p.get_device_id()
    # Unreadable file — must generate a fresh UUID, not crash.
    assert isinstance(device_id, str)
    assert len(device_id) > 0


def test_device_id_returns_in_memory_id_when_persist_dir_unwritable(tmp_path, monkeypatch):
    path = tmp_path / "no_write" / "device_id"

    import pathlib

    original_mkdir = pathlib.Path.mkdir

    def raise_on_mkdir(self, *args, **kwargs):
        if self == path.parent:
            raise OSError("read-only filesystem")
        return original_mkdir(self, *args, **kwargs)

    monkeypatch.setattr(pathlib.Path, "mkdir", raise_on_mkdir)
    p = DefaultDeviceIdProvider(persist_path=path)
    device_id = p.get_device_id()
    # Unwritable dir — must still return a valid in-memory UUID, not crash.
    assert isinstance(device_id, str)
    assert len(device_id) > 0
