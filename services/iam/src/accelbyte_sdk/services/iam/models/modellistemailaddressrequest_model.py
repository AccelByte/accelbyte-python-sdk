# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelListEmailAddressRequest:
    """Request containing a list of email addresses."""

    list_email_address_request: list[str]
    """List of email addresses."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelListEmailAddressRequest":
        return cls(
            list_email_address_request=d.get("listEmailAddressRequest", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.list_email_address_request is not None:
            out["listEmailAddressRequest"] = self.list_email_address_request
        return out
