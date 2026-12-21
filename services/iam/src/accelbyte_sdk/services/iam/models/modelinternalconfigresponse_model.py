# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelInternalConfigResponse:
    """Internal namespace configuration for user search settings."""

    search_query_max_length: int
    """Upper limit on search query length. Queries longer than this return empty results."""
    search_query_max_length_for_email: int
    """Upper limit on search query length for email queries. Email queries longer than this return empty results."""
    search_query_min_length: int
    """Required search query length. Queries shorter than this return empty results."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInternalConfigResponse":
        return cls(
            search_query_max_length=d.get("searchQueryMaxLength"),
            search_query_max_length_for_email=d.get("searchQueryMaxLengthForEmail"),
            search_query_min_length=d.get("searchQueryMinLength"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.search_query_max_length is not None:
            out["searchQueryMaxLength"] = self.search_query_max_length
        if self.search_query_max_length_for_email is not None:
            out["searchQueryMaxLengthForEmail"] = self.search_query_max_length_for_email
        if self.search_query_min_length is not None:
            out["searchQueryMinLength"] = self.search_query_min_length
        return out
