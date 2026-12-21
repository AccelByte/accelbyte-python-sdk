# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import hashlib
import hmac
import re
import uuid

from accelbyte_sdk.core.auth.default_device_id_provider import (
    DefaultDeviceIdProvider,
    _hmac_sha1_hex,
)

# Multicast bit set: uuid.getnode() returns this kind of value when no hardware address is found.
RANDOM_NODE = 0x010000000001
MAC = 0xA2B2C3D4E5F6
MAC_HEX = "a2b2c3d4e5f6"
RAW_MAC_RE = re.compile(r"^[0-9a-f]{12}$")
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


def use_node(monkeypatch, node: int) -> None:
    monkeypatch.setattr(uuid, "getnode", lambda: node)


def test_hmac_sha1_known_vector():
    assert (
        _hmac_sha1_hex("The quick brown fox jumps over the lazy dog", "key")
        == "de7c9b85b8b78aa6bc8a7a36f70a90701c9db4d9"
    )


def test_hmac_empty_key_falls_back_to_single_zero_byte():
    expected = hmac.new(b"\x00", b"a2b2c3d4e5f6", hashlib.sha1).hexdigest()
    assert _hmac_sha1_hex("a2b2c3d4e5f6", "") == expected


def test_mac_level_derives_hmac_of_mac_keyed_by_publisher_namespace(tmp_path, monkeypatch):
    use_node(monkeypatch, MAC)
    p = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id", publisher_namespace="pub-ns")
    expected = hmac.new(b"pub-ns", MAC_HEX.encode("utf-8"), hashlib.sha1).hexdigest()
    assert p.get_device_id() == expected


def test_mac_level_falls_back_to_zero_byte_key_without_namespace(tmp_path, monkeypatch):
    use_node(monkeypatch, MAC)
    p = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id")
    expected = hmac.new(b"\x00", MAC_HEX.encode("utf-8"), hashlib.sha1).hexdigest()
    assert p.get_device_id() == expected


def test_derived_id_is_persisted_and_not_raw_mac(tmp_path, monkeypatch):
    use_node(monkeypatch, MAC)
    path = tmp_path / "device_id"
    p = DefaultDeviceIdProvider(persist_path=path, publisher_namespace="pub-ns")
    derived = p.get_device_id()

    assert path.read_text(encoding="utf-8") == derived
    assert not RAW_MAC_RE.match(derived)
    assert MAC_HEX not in derived
    assert MAC_HEX not in path.read_text(encoding="utf-8")


def test_persisted_id_wins_over_mac(tmp_path, monkeypatch):
    path = tmp_path / "device_id"
    path.write_text("already-persisted", encoding="utf-8")
    use_node(monkeypatch, MAC)
    p = DefaultDeviceIdProvider(persist_path=path, publisher_namespace="pub-ns")
    assert p.get_device_id() == "already-persisted"


def test_second_provider_reads_persisted_derived_id(tmp_path, monkeypatch):
    use_node(monkeypatch, MAC)
    path = tmp_path / "device_id"
    first = DefaultDeviceIdProvider(persist_path=path, publisher_namespace="pub-ns").get_device_id()
    # Even if the MAC changes later (VPN, docking), the persisted id stays stable.
    use_node(monkeypatch, 0x0200000000AA)
    second = DefaultDeviceIdProvider(persist_path=path, publisher_namespace="pub-ns").get_device_id()
    assert second == first


def test_multicast_node_falls_back_to_persisted_guid(tmp_path, monkeypatch):
    use_node(monkeypatch, RANDOM_NODE)
    path = tmp_path / "device_id"
    derived = DefaultDeviceIdProvider(persist_path=path, publisher_namespace="pub-ns").get_device_id()
    assert UUID_RE.match(derived)
    assert path.read_text(encoding="utf-8") == derived


def test_zero_node_is_treated_as_no_mac(tmp_path, monkeypatch):
    use_node(monkeypatch, 0)
    derived = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id").get_device_id()
    assert UUID_RE.match(derived)


def test_guid_fallback_when_getnode_raises(tmp_path, monkeypatch):
    def boom():
        raise OSError("no interfaces")

    monkeypatch.setattr(uuid, "getnode", boom)
    derived = DefaultDeviceIdProvider(persist_path=tmp_path / "device_id").get_device_id()
    assert UUID_RE.match(derived)
