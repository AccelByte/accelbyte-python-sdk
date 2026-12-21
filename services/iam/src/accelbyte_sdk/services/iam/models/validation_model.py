# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonavatarconfig_model import AccountcommonAvatarConfig
from .validationdescription_model import ValidationDescription


@dataclass(kw_only=True)
class Validation:
    """Input validation rules for a user field, including character restrictions and length limits."""

    allow_all_special_characters: bool
    """Allow all special Characters non words."""
    allow_digit: bool
    """Permits digit characters (0-9)."""
    allow_letter: bool
    """Permits letter characters."""
    allow_space: bool
    """Permits space characters."""
    allow_unicode: bool
    """Permits Unicode characters."""
    avatar_config: AccountcommonAvatarConfig | None = None
    """Avatar URL validation configuration. When provided, overrides all other validation rules."""
    blocked_word: list[str]
    """List of blocked words not allowed in the field value."""
    description: list[ValidationDescription]
    """Localized validation error messages."""
    is_custom_regex: bool
    """Uses a custom regular expression for validation."""
    letter_case: str
    """Required letter case for the field value."""
    max_length: int
    """Upper limit on character count."""
    max_repeating_alpha_num: int
    """Upper limit on consecutive alphanumeric characters."""
    max_repeating_special_character: int
    """Upper limit on consecutive special characters."""
    min_char_type: int
    """Required count of distinct character types."""
    min_length: int
    """Required character count."""
    profanity_filter: str
    """Profanity filter level applied to the field value."""
    regex: str
    """Custom regular expression pattern for validation."""
    special_character_location: str
    """Allowed positions for special characters in the field value."""
    special_characters: list[str]
    """List of allowed special characters."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Validation":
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
                ValidationDescription.from_dict(x) for x in d.get("description") or []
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
