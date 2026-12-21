# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonavatarconfig_model import AccountcommonAvatarConfig
from .accountcommoninputvalidationdescription_model import (
    AccountcommonInputValidationDescription,
)


@dataclass(kw_only=True)
class ModelValidationDetail:
    """Validation rules for an input string, including character restrictions, length limits, and regex patterns."""

    allow_all_special_characters: bool
    """Permits all special characters."""
    allow_digit: bool
    """Permits digit characters (0–9)."""
    allow_letter: bool
    """Permits letter characters (a–z, A–Z)."""
    allow_space: bool
    """Permits space characters."""
    allow_unicode: bool
    """Permits Unicode characters beyond ASCII."""
    avatar_config: AccountcommonAvatarConfig | None = None
    """Optional avatar validation config override. When present, this configuration takes precedence over global validation settings."""
    blocked_word: list[str]
    """List of words blocked from use in this input field."""
    description: list[AccountcommonInputValidationDescription]
    """List of human-readable validation rule descriptions."""
    is_custom_regex: bool
    """Uses a custom regex pattern instead of the built-in rules."""
    letter_case: str
    """Letter case restriction. Valid values: lowercase, uppercase, mixed."""
    max_length: int
    """Upper limit on character count."""
    max_repeating_alpha_num: int
    """Upper limit on consecutive repeating alphanumeric characters."""
    max_repeating_special_character: int
    """Upper limit on consecutive repeating special characters."""
    min_char_type: int
    """Required count of distinct character types."""
    min_length: int
    """Required character count."""
    profanity_filter: str | None = None
    """Profanity filtering level applied to the input."""
    regex: str
    """Custom regular expression pattern the input must match."""
    special_character_location: str
    """Allowed position(s) for special characters within the input."""
    special_characters: list[str]
    """List of permitted special characters."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelValidationDetail":
        return cls(
            allow_all_special_characters=d.get("allowAllSpecialCharacters"),
            allow_digit=d.get("allowDigit"),
            allow_letter=d.get("allowLetter"),
            allow_space=d.get("allowSpace"),
            allow_unicode=d.get("allowUnicode"),
            avatar_config=AccountcommonAvatarConfig.from_dict(d["avatarConfig"])
            if d.get("avatarConfig")
            else None,
            blocked_word=d.get("blockedWord", []),
            description=[
                AccountcommonInputValidationDescription.from_dict(x)
                for x in d.get("description") or []
            ],
            is_custom_regex=d.get("isCustomRegex"),
            letter_case=d.get("letterCase"),
            max_length=d.get("maxLength"),
            max_repeating_alpha_num=d.get("maxRepeatingAlphaNum"),
            max_repeating_special_character=d.get("maxRepeatingSpecialCharacter"),
            min_char_type=d.get("minCharType"),
            min_length=d.get("minLength"),
            profanity_filter=d.get("profanityFilter"),
            regex=d.get("regex"),
            special_character_location=d.get("specialCharacterLocation"),
            special_characters=d.get("specialCharacters", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allow_all_special_characters is not None:
            out["allowAllSpecialCharacters"] = self.allow_all_special_characters
        if self.allow_digit is not None:
            out["allowDigit"] = self.allow_digit
        if self.allow_letter is not None:
            out["allowLetter"] = self.allow_letter
        if self.allow_space is not None:
            out["allowSpace"] = self.allow_space
        if self.allow_unicode is not None:
            out["allowUnicode"] = self.allow_unicode
        if self.avatar_config is not None:
            out["avatarConfig"] = self.avatar_config.to_dict()
        if self.blocked_word is not None:
            out["blockedWord"] = self.blocked_word
        if self.description is not None:
            out["description"] = [x.to_dict() for x in self.description]
        if self.is_custom_regex is not None:
            out["isCustomRegex"] = self.is_custom_regex
        if self.letter_case is not None:
            out["letterCase"] = self.letter_case
        if self.max_length is not None:
            out["maxLength"] = self.max_length
        if self.max_repeating_alpha_num is not None:
            out["maxRepeatingAlphaNum"] = self.max_repeating_alpha_num
        if self.max_repeating_special_character is not None:
            out["maxRepeatingSpecialCharacter"] = self.max_repeating_special_character
        if self.min_char_type is not None:
            out["minCharType"] = self.min_char_type
        if self.min_length is not None:
            out["minLength"] = self.min_length
        if self.profanity_filter is not None:
            out["profanityFilter"] = self.profanity_filter
        if self.regex is not None:
            out["regex"] = self.regex
        if self.special_character_location is not None:
            out["specialCharacterLocation"] = self.special_character_location
        if self.special_characters is not None:
            out["specialCharacters"] = self.special_characters
        return out
