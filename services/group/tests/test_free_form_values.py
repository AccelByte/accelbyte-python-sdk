# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.services.group.models import ModelsGroupRuleResponseV1GroupCustomRule as FreeForm


@pytest.mark.parametrize(
    "value",
    [None, {}, [], [1, "a"], "text", 5, True, False, 0, {"a": [1, 2]}],
)
def test_value_is_kept(value):
    out = FreeForm.from_dict(value)

    assert out == value
    if isinstance(value, dict):
        assert isinstance(out, FreeForm)
        assert out.to_dict() == value
    else:
        assert not isinstance(out, FreeForm)


def test_json_encoded_object_is_decoded():
    out = FreeForm.from_dict('{"sdkTestRule":"sdk-test-rule"}')

    assert isinstance(out, FreeForm)
    assert out.to_dict() == {"sdkTestRule": "sdk-test-rule"}


def test_json_encoded_array_is_decoded():
    assert FreeForm.from_dict('[1, "a"]') == [1, "a"]


def test_non_json_string_is_kept():
    assert FreeForm.from_dict("not json") == "not json"


def test_json_scalar_string_is_kept_as_string():
    assert FreeForm.from_dict("5") == "5"
    assert FreeForm.from_dict("true") == "true"
