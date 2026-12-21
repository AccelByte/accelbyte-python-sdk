# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.core.auth.permission import Permission, match_permissions, replace_resource
from accelbyte_sdk.core.auth.providers import NamespaceContext

from . import fixtures_support as fx


@pytest.mark.parametrize("c", fx.load()["permissionCases"], ids=lambda c: c["name"])
def test_permission_cases(c):
    ctxs = {}
    if c["namespaceContext"]:
        n = c["namespaceContext"]
        ctxs[c["tokenNamespace"]] = NamespaceContext(
            n["namespace"], n["type"], n["publisherNamespace"], n["studioNamespace"]
        )
    wanted = replace_resource(c["wantedResource"], c["namespace"] or "", c["userId"] or "")
    got = match_permissions([Permission(c["grantedResource"], c["grantedAction"])], wanted, c["wantedAction"], ctxs)
    assert got == c["expected"]
