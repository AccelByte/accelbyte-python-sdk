# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.services.iam.models import (
    ClientmodelDefaultFieldValue,
    ClientmodelDefaultFieldValueValue,
    ModelCursorGetUserResponse,
    ModelCursorGetUserResponseData,
)


def test_free_form_value_keeps_array_scalar_and_null():
    for value in ([], [1, "a"], "text", 5, True):
        assert ClientmodelDefaultFieldValueValue.from_dict(value) == value
    assert ClientmodelDefaultFieldValueValue.from_dict(None) is None
    assert ClientmodelDefaultFieldValueValue.from_dict({"a": 1}) == {"a": 1}


def test_cursor_response_items_keep_any_json_value():
    wire = {"data": [{"a": 1}, [1, 2], "x", 3, None], "paging": {}}
    m = ModelCursorGetUserResponse.from_dict(wire)

    assert isinstance(m.data[0], ModelCursorGetUserResponseData)
    assert m.data[1:] == [[1, 2], "x", 3, None]
    assert m.to_dict()["data"] == wire["data"]
