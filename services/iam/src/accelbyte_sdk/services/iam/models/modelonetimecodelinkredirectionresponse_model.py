# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelOneTimeCodeLinkRedirectionResponse:
    """Redirect URI returned after consuming a one-time code link."""

    redirect_uri: str
    """Redirect URI to navigate to after the one-time code link completes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelOneTimeCodeLinkRedirectionResponse":
        return cls(
            redirect_uri=d.get("redirectUri"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        return out
