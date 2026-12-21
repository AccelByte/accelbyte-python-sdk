# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json

import pytest

from accelbyte_sdk.core.ws import json_envelope, jsonrpc, keyed_json
from accelbyte_sdk.core.ws.awesome_format import AwesomeFormatCodec, parse
from accelbyte_sdk.core.ws.codec import WsFrame
from accelbyte_sdk.core.ws.json_envelope import JsonEnvelopeCodec
from accelbyte_sdk.core.ws.jsonrpc import FragmentAssembler, JsonRpcCodec
from accelbyte_sdk.core.ws.keyed_json import KeyedJsonCodec


# ── awesomeformat ────────────────────────────────────────────────────────────


def test_awesome_encode_puts_type_and_id_first():
    raw = AwesomeFormatCodec().encode("partyCreateRequest", "7", {"a": "b"})
    assert raw.splitlines()[:2] == ["type: partyCreateRequest", "id: 7"]
    assert parse(raw) == {"type": "partyCreateRequest", "id": "7", "a": "b"}


def test_awesome_encode_without_id():
    assert "id" not in parse(AwesomeFormatCodec().encode("heartbeat", None, {}))


def test_awesome_decode_frame_carries_full_field_map():
    [frame] = AwesomeFormatCodec().decode("type: partyCreateResponse\nid: 3\ncode: 0\npartyID: p")
    assert frame.type == "partyCreateResponse"
    assert frame.id == "3"
    assert frame.payload["partyID"] == "p" and frame.payload["code"] == "0"


def test_awesome_decode_unparseable_id_is_none():
    [frame] = AwesomeFormatCodec().decode("type: x\nid: abc")
    assert frame.id is None


def test_awesome_decode_garbage_yields_nothing():
    assert AwesomeFormatCodec().decode("no type here") == []


# ── JSON-RPC ─────────────────────────────────────────────────────────────────


def test_jsonrpc_encode_is_plain_json_without_markers():
    raw = JsonRpcCodec().encode("sendChat", "1", {"topicId": "t", "message": "hi"})
    assert not raw.startswith(jsonrpc.FRAME_START)
    assert json.loads(raw) == {
        "jsonrpc": "2.0",
        "id": "1",
        "method": "sendChat",
        "params": {"topicId": "t", "message": "hi"},
    }


def test_jsonrpc_encode_none_params_is_empty_object():
    assert json.loads(jsonrpc.encode("1", "actionGetUserConfig"))["params"] == {}


def test_jsonrpc_decode_framed_response():
    raw = 'CaSr{"jsonrpc":"2.0","id":"5","method":"sendChatResponse","result":{"chatId":"c"}}CaEd'
    [frame] = JsonRpcCodec().decode(raw)
    assert frame == WsFrame(type="sendChatResponse", id="5", payload={"chatId": "c"})


def test_jsonrpc_decode_numeric_id_normalised_to_str():
    [frame] = JsonRpcCodec().decode('{"jsonrpc":"2.0","id":5,"result":{}}')
    assert frame.id == "5"


def test_jsonrpc_decode_error_response():
    raw = '{"jsonrpc":"2.0","id":"2","error":{"code":20001,"message":"bad"}}'
    [frame] = JsonRpcCodec().decode(raw)
    assert frame.error == {"code": 20001, "message": "bad"}


def test_jsonrpc_decode_event_uses_method_and_params():
    [frame] = JsonRpcCodec().decode('CaSr{"jsonrpc":"2.0","method":"eventConnected","params":{"sessionId":"s"}}CaEd')
    assert frame.type == "eventConnected"
    assert frame.id is None
    assert frame.payload == {"sessionId": "s"}


def test_jsonrpc_roundtrip_through_codec():
    codec = JsonRpcCodec()
    request = json.loads(codec.encode("queryChat", "9", {"topicId": "t"}))
    reply = {"jsonrpc": "2.0", "id": request["id"], "method": request["method"], "result": {"data": []}}
    [frame] = codec.decode("CaSr" + json.dumps(reply) + "CaEd")
    assert frame.id == "9" and frame.payload == {"data": []}


def test_jsonrpc_fragments_are_reassembled():
    codec = JsonRpcCodec()
    msg = '{"jsonrpc":"2.0","method":"eventNewChat","params":{"message":"hello"}}'
    assert codec.decode("CaSr" + msg[:10]) == []
    assert codec.decode(msg[10:30]) == []
    [frame] = codec.decode(msg[30:] + "CaEd")
    assert frame.payload == {"message": "hello"}


def test_jsonrpc_reset_drops_partial_message():
    codec = JsonRpcCodec()
    codec.decode('CaSr{"jsonrpc":')
    codec.reset()
    [frame] = codec.decode('{"jsonrpc":"2.0","method":"eventServerShutdown"}')
    assert frame.type == "eventServerShutdown"


@pytest.mark.parametrize("raw", ["", "not json", "[1,2]", "CaSrCaEd"])
def test_jsonrpc_decode_invalid_yields_nothing(raw):
    assert JsonRpcCodec().decode(raw) == []


def test_fragment_assembler_unframed_frame_is_complete():
    assert FragmentAssembler().process('{"a":1}') == '{"a":1}'


# ── json-envelope ────────────────────────────────────────────────────────────


def test_envelope_decode_unwraps_payload():
    raw = '{"MessageID":"","Code":200,"topic":"DSHUB_CONNECTED","payload":{"connectionId":"abc"}}'
    [frame] = JsonEnvelopeCodec().decode(raw)
    assert frame.type == "DSHUB_CONNECTED"
    assert frame.payload == {"connectionId": "abc"}
    assert frame.id is None


def test_envelope_decode_string_payload():
    raw = json.dumps({"topic": "serverClaimed", "payload": json.dumps({"session_id": "s1"})})
    [frame] = JsonEnvelopeCodec().decode(raw)
    assert frame.payload == {"session_id": "s1"}


def test_envelope_decode_without_payload_falls_back_to_top_level():
    [frame] = JsonEnvelopeCodec().decode('{"topic":"SESSION_ENDED_NOTIF","session_id":"s","is_active":false}')
    assert frame.payload == {"session_id": "s", "is_active": False}


def test_envelope_roundtrip():
    codec = JsonEnvelopeCodec()
    raw = codec.encode("SOME_TOPIC", "4", {"k": "v"})
    assert json.loads(raw) == {"topic": "SOME_TOPIC", "id": "4", "payload": {"k": "v"}}
    [frame] = codec.decode(raw)
    assert frame == WsFrame(type="SOME_TOPIC", id="4", payload={"k": "v"})


def test_envelope_encode_without_id():
    assert "id" not in json.loads(json_envelope.encode("T", None, None))


@pytest.mark.parametrize("raw", ["", "{", "[]", "3"])
def test_envelope_decode_invalid_yields_nothing(raw):
    assert JsonEnvelopeCodec().decode(raw) == []


# ── keyed-json ───────────────────────────────────────────────────────────────


def test_keyed_encode_wraps_payload_under_key():
    assert json.loads(KeyedJsonCodec().encode("ready", None, {"dsid": "ds_1"})) == {"ready": {"dsid": "ds_1"}}


def test_keyed_encode_none_payload_is_empty_object():
    assert keyed_json.encode("heartbeat") == '{"heartbeat":{}}'


def test_keyed_roundtrip():
    codec = KeyedJsonCodec()
    [frame] = codec.decode(codec.encode("drain", None, {"currentState": "Ready"}))
    assert frame == WsFrame(type="drain", payload={"currentState": "Ready"})


def test_keyed_has_no_correlation():
    assert KeyedJsonCodec.supports_correlation is False


@pytest.mark.parametrize("raw", ["", "{}", "nope", "[1]"])
def test_keyed_decode_invalid_yields_nothing(raw):
    assert KeyedJsonCodec().decode(raw) == []
