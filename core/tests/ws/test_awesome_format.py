# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.ws.awesome_format import parse, serialize, parse_list


def test_parse_basic():
    result = parse("type: partyCreateResponse\nid: 1\ncode: 0\npartyID: abc")
    assert result == {"type": "partyCreateResponse", "id": "1", "code": "0", "partyID": "abc"}

def test_parse_returns_none_on_empty():
    assert parse("") is None

def test_parse_returns_none_on_no_type():
    assert parse("id: 1\ncode: 0") is None

def test_parse_skips_blank_lines():
    result = parse("type: foo\n\nid: 1\n")
    assert result == {"type": "foo", "id": "1"}

def test_serialize_type_first():
    result = serialize({"code": "0", "type": "partyCreateRequest", "id": "1"})
    lines = result.splitlines()
    assert lines[0] == "type: partyCreateRequest"

def test_serialize_roundtrip():
    fields = {"type": "foo", "id": "42", "bar": "baz"}
    assert parse(serialize(fields)) == fields

def test_parse_list_trailing_comma():
    assert parse_list("[a,b,c,]") == ["a", "b", "c"]

def test_parse_list_no_trailing_comma():
    assert parse_list("[a,b,c]") == ["a", "b", "c"]

def test_parse_list_empty_string():
    assert parse_list("") == []

def test_parse_list_single():
    assert parse_list("[x]") == ["x"]

def test_parse_list_strips_whitespace():
    assert parse_list("[ a , b ]") == ["a", "b"]
