# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .validationerror_model import ValidationError


@dataclass(kw_only=True)
class HTTPValidationError:
    """Error response returned when request validation fails."""

    detail: list[ValidationError] | None = None
    """List of individual validation errors describing which fields failed and why."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "HTTPValidationError":
        return cls(
            detail=[ValidationError.from_dict(x) for x in d.get("detail") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.detail is not None:
            out["detail"] = [x.to_dict() for x in self.detail]
        return out
