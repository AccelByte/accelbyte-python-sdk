# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import base64

import pytest

from accelbyte_sdk.core.auth.claims import NamespaceRole, Permission, parse_access_token

from . import fixtures_support as fx


def enc(s: str) -> str:
    return base64.urlsafe_b64encode(s.encode()).rstrip(b"=").decode()


@pytest.mark.parametrize(
    "tok",
    [
        fx.token("empty_string")["jwt"],
        fx.token("malformed_two_parts")["jwt"],
        "a.b.c.d",
        "a.!!!.c",
        "a." + enc("not json") + ".c",
        "a." + enc("null") + ".c",
        "a." + enc("[1]") + ".c",
        "a." + enc('{"permissions":"x"}') + ".c",
        "a." + enc('{"roles":[1]}') + ".c",
        "a." + enc('{"exp":"x"}') + ".c",
        "a." + enc('{"aud":5}') + ".c",
        "a." + enc('{"permissions":[{"Resource":"r","Action":"x"}]}') + ".c",
        "a." + enc('{"exp":1e999}') + ".c",
        "a.é.c",
        None,
        123,
    ],
)
def test_parse_malformed(tok):
    r = parse_access_token(tok)
    assert r.is_err() and r.ok is None


def test_parse_fields():
    c = parse_access_token(fx.token("namespace_role_grant")["jwt"]).ok
    assert (c.namespace, c.subject, c.expires_at, c.issued_at, c.client_id, c.issuer) == (
        "testns", "user-0001", 4102444800, 1700000000, "client-0001", "https://iam.test.example")
    assert len(c.audience) == 1
    assert c.namespace_roles == [NamespaceRole("role-ns-1", "testns")]
    c = parse_access_token(fx.token("wildcard_grant")["jwt"]).ok
    assert c.permissions == [Permission("ADMIN:NAMESPACE:*:USER:*", 6)]
    assert parse_access_token(fx.token("valid")["jwt"]).ok.parent_namespace == "testpub"
    assert parse_access_token(fx.token("extend_namespace_mismatch")["jwt"]).ok.extend_namespace == "othergame"
    assert parse_access_token(fx.token("audience_string_matches")["jwt"]).ok.audience == ["testns"]


@pytest.mark.parametrize(
    "payload",
    [
        '{"exp":true}',
        '{"iat":false}',
        '{"permissions":[{"Resource":"r","Action":true}]}',
        '{"exp":9223372036854775808}',
        '{"iat":-9223372036854775809}',
        '{"permissions":[{"Resource":"r","Action":18446744073709551615}]}',
        '{"exp":1e30}',
    ],
)
def test_parse_rejects_booleans_and_out_of_int64_numbers(payload):
    r = parse_access_token("a." + enc(payload) + ".c")
    assert r.is_err() and r.ok is None


def test_parse_accepts_int64_bounds():
    r = parse_access_token("a." + enc('{"exp":9223372036854775807,"iat":-9223372036854775808}') + ".c")
    assert r.is_ok() and r.ok.expires_at == 2**63 - 1 and r.ok.issued_at == -(2**63)
