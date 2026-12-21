# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.services.group.models import ModelsGroupRuleResponse


def test_custom_rule_as_json_string_is_decoded():
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": "{\"sdkTestRule\":\"sdk-test-rule\"}",
        "groupPredefinedRules": [],
    })

    assert dict(m.group_custom_rule) == {"sdkTestRule": "sdk-test-rule"}
    assert m.to_dict()["groupCustomRule"] == {"sdkTestRule": "sdk-test-rule"}


def test_custom_rule_as_object_is_kept():
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": {"sdkTestRule": "sdk-test-rule"},
        "groupPredefinedRules": [],
    })

    assert dict(m.group_custom_rule) == {"sdkTestRule": "sdk-test-rule"}


def test_custom_rule_non_json_string_is_kept():
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": "not json",
        "groupPredefinedRules": [],
    })

    assert m.group_custom_rule == "not json"
    assert m.to_dict()["groupCustomRule"] == "not json"


def test_custom_rule_empty_array_is_kept():
    # live backend: groupCustomRule is [] on get
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": [],
        "groupPredefinedRules": [],
    })

    assert m.group_custom_rule == []
    assert m.to_dict()["groupCustomRule"] == []


def test_custom_rule_null_is_none():
    # live backend: groupCustomRule is null on create
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": None,
        "groupPredefinedRules": [],
    })

    assert m.group_custom_rule is None
    assert "groupCustomRule" not in m.to_dict()


def test_custom_rule_json_encoded_array_is_decoded():
    m = ModelsGroupRuleResponse.from_dict({
        "groupCustomRule": "[1, \"a\"]",
        "groupPredefinedRules": [],
    })

    assert m.group_custom_rule == [1, "a"]


def test_request_model_serializes_raw_values():
    for value in ({"a": 1}, [1, "a"], "text", 5, True):
        m = ModelsGroupRuleResponse(
            group_custom_rule=value, group_predefined_rules=[]
        )
        assert m.to_dict()["groupCustomRule"] == value
