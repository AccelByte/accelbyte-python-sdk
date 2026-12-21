# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.services.lobby import Lobby

_PAGING = {"previous": "", "next": "", "first": "", "last": ""}

# Live dev response shapes (2026-10-01 probe).
_IDS = {"friendIDs": ["f1"], "paging": _PAGING}
_WITH_TIME = {"data": [], "paging": _PAGING}


@pytest.mark.parametrize("op, body, field", [
    ("list", _IDS, "friend_i_ds"),
    ("list_my_incoming_requests", _IDS, "friend_i_ds"),
    ("list_my_outgoing_requests", _IDS, "friend_i_ds"),
    ("list_my_incoming_requests_with_time", _WITH_TIME, "data"),
    ("list_my_outgoing_requests_with_time", _WITH_TIME, "data"),
])
async def test_friend_list_returns_single_paged_object(fake_sdk, op, body, field):
    sdk = await fake_sdk(body)

    r = await getattr(Lobby(sdk).friends, op)(namespace="ns")

    assert r.is_ok(), r.err
    assert not isinstance(r.ok, list)
    assert getattr(r.ok, field) == (["f1"] if field == "friend_i_ds" else [])
    await sdk.close()
