# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.services.chat.chat_ws_models import QueryTopicByIDResponse

# Shape of the live dev response: "data" is one topic object, not an array.
_FRAME = {
    "processed": 1,
    "data": {"topicId": "t1", "name": "n", "type": "GROUP", "members": ["u1"]},
}


def test_query_topic_by_id_data_is_object():
    r = QueryTopicByIDResponse.from_dict(_FRAME)

    assert isinstance(r.data, dict)
    assert r.data["topicId"] == "t1"
    assert r.to_dict() == _FRAME
