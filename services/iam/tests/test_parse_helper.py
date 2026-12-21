# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.services.iam._helpers import parse


def _response(body: bytes) -> HttpResponse:
    return HttpResponse(status_code=200, body=body)


def test_parse_valid_body_builds_result():
    result = parse(_response(b'{"a": 1}'), lambda data: data["a"])
    assert result.is_ok()
    assert result.ok == 1


def test_parse_malformed_json_is_parse_error_not_exception():
    result = parse(_response(b"{not json"), lambda data: data)
    assert result.is_err()
    assert result.err.kind() == ErrorKind.PARSE_ERROR


def test_parse_wrong_shape_is_parse_error():
    result = parse(_response(b"[1, 2]"), lambda data: data["missing"])
    assert result.is_err()
    assert result.err.kind() == ErrorKind.PARSE_ERROR


def test_parse_empty_body_passes_none_to_builder():
    result = parse(_response(b""), lambda data: data)
    assert result.is_ok()
    assert result.ok is None
